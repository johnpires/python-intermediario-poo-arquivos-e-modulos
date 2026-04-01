"""Modelos de usuários da biblioteca."""
from abc import ABC, abstractmethod


class Usuario(ABC):
    """Classe base para usuários da biblioteca."""

    def __init__(self, nome: str, email: str):
        self.nome = nome
        self.email = email
        self.emprestimos_ativos: list[str] = []

    @property
    @abstractmethod
    def limite_emprestimos(self) -> int:
        pass

    @property
    def pode_pegar(self) -> bool:
        return len(self.emprestimos_ativos) < self.limite_emprestimos

    def registrar_emprestimo(self, item_id: str):
        if not self.pode_pegar:
            raise ValueError(
                f"{self.nome} atingiu o limite de {self.limite_emprestimos} empréstimos"
            )
        self.emprestimos_ativos.append(item_id)

    def registrar_devolucao(self, item_id: str):
        if item_id not in self.emprestimos_ativos:
            raise ValueError(f"Empréstimo do item {item_id} não encontrado para {self.nome}")
        self.emprestimos_ativos.remove(item_id)

    def to_dict(self) -> dict:
        return {
            "nome": self.nome,
            "email": self.email,
            "tipo": self.__class__.__name__,
            "emprestimos_ativos": self.emprestimos_ativos,
        }

    def __str__(self):
        return (
            f"{self.nome} <{self.email}> "
            f"[{self.__class__.__name__}] "
            f"— {len(self.emprestimos_ativos)}/{self.limite_emprestimos} empréstimos"
        )

    def __repr__(self):
        return f"{self.__class__.__name__}(nome='{self.nome}', email='{self.email}')"


class UsuarioComum(Usuario):
    """Usuário comum — máximo 3 empréstimos simultâneos."""

    @property
    def limite_emprestimos(self) -> int:
        return 3


class UsuarioPesquisador(Usuario):
    """Pesquisador — máximo 10 empréstimos simultâneos."""

    def __init__(self, nome: str, email: str, area_pesquisa: str):
        super().__init__(nome, email)
        self.area_pesquisa = area_pesquisa

    @property
    def limite_emprestimos(self) -> int:
        return 10

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["area_pesquisa"] = self.area_pesquisa
        return data

    def __str__(self):
        return super().__str__() + f" | Pesquisa: {self.area_pesquisa}"
