"""Modelos de itens do acervo da biblioteca."""
from abc import ABC, abstractmethod
from datetime import datetime
import uuid


class ItemAcervo(ABC):
    """Classe base abstrata para todos os itens do acervo."""

    def __init__(self, titulo: str, ano: int, disponivel: bool = True):
        self._id = str(uuid.uuid4())[:8]
        self._titulo = titulo
        self._ano = ano
        self._disponivel = disponivel
        self._data_cadastro = datetime.now().isoformat()

    @property
    def id(self) -> str:
        return self._id

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def ano(self) -> int:
        return self._ano

    @property
    def disponivel(self) -> bool:
        return self._disponivel

    @disponivel.setter
    def disponivel(self, valor: bool):
        self._disponivel = valor

    @abstractmethod
    def tipo(self) -> str:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: dict):
        pass

    def __str__(self):
        status = "✓ Disponível" if self._disponivel else "✗ Emprestado"
        return f"[{self.tipo()}] {self._titulo} ({self._ano}) — {status}"

    def __repr__(self):
        return f"{self.__class__.__name__}(id='{self._id}', titulo='{self._titulo}')"


class Livro(ItemAcervo):
    """Representa um livro no acervo."""

    def __init__(self, titulo: str, autor: str, isbn: str, ano: int, disponivel: bool = True):
        super().__init__(titulo, ano, disponivel)
        self.autor = autor
        self.isbn = isbn

    def tipo(self) -> str:
        return "LIVRO"

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "tipo": self.tipo(),
            "titulo": self._titulo,
            "autor": self.autor,
            "isbn": self.isbn,
            "ano": self._ano,
            "disponivel": self._disponivel,
            "data_cadastro": self._data_cadastro,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Livro":
        livro = cls(
            titulo=data["titulo"],
            autor=data["autor"],
            isbn=data["isbn"],
            ano=data["ano"],
            disponivel=data.get("disponivel", True),
        )
        livro._id = data["id"]
        livro._data_cadastro = data.get("data_cadastro", "")
        return livro


class Revista(ItemAcervo):
    """Representa uma revista no acervo."""

    def __init__(self, titulo: str, editora: str, numero: int, ano: int, disponivel: bool = True):
        super().__init__(titulo, ano, disponivel)
        self.editora = editora
        self.numero = numero

    def tipo(self) -> str:
        return "REVISTA"

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "tipo": self.tipo(),
            "titulo": self._titulo,
            "editora": self.editora,
            "numero": self.numero,
            "ano": self._ano,
            "disponivel": self._disponivel,
            "data_cadastro": self._data_cadastro,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Revista":
        revista = cls(
            titulo=data["titulo"],
            editora=data["editora"],
            numero=data["numero"],
            ano=data["ano"],
            disponivel=data.get("disponivel", True),
        )
        revista._id = data["id"]
        return revista


class DVD(ItemAcervo):
    """Representa um DVD no acervo."""

    def __init__(self, titulo: str, diretor: str, duracao_min: int, ano: int, disponivel: bool = True):
        super().__init__(titulo, ano, disponivel)
        self.diretor = diretor
        self.duracao_min = duracao_min

    def tipo(self) -> str:
        return "DVD"

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "tipo": self.tipo(),
            "titulo": self._titulo,
            "diretor": self.diretor,
            "duracao_min": self.duracao_min,
            "ano": self._ano,
            "disponivel": self._disponivel,
            "data_cadastro": self._data_cadastro,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "DVD":
        dvd = cls(
            titulo=data["titulo"],
            diretor=data["diretor"],
            duracao_min=data["duracao_min"],
            ano=data["ano"],
            disponivel=data.get("disponivel", True),
        )
        dvd._id = data["id"]
        return dvd


# Factory para instanciar itens a partir de dicionários
ITEM_FACTORY = {
    "LIVRO": Livro.from_dict,
    "REVISTA": Revista.from_dict,
    "DVD": DVD.from_dict,
}
