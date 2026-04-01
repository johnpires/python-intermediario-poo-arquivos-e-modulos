"""Camada de persistência em JSON."""
import json
from pathlib import Path
from typing import List, Dict, Optional, Callable, Any


class JSONStorage:
    """Gerencia persistência de dados em arquivos JSON."""

    def __init__(self, caminho: str):
        self.caminho = Path(caminho)
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        if not self.caminho.exists():
            self.caminho.write_text("[]", encoding="utf-8")

    def carregar(self) -> List[dict]:
        try:
            conteudo = self.caminho.read_text(encoding="utf-8")
            return json.loads(conteudo)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def salvar(self, dados: List[dict]) -> None:
        self.caminho.write_text(
            json.dumps(dados, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def adicionar(self, item: dict) -> None:
        dados = self.carregar()
        dados.append(item)
        self.salvar(dados)

    def atualizar(self, id_campo: str, id_valor: Any, novos_dados: dict) -> bool:
        dados = self.carregar()
        for i, item in enumerate(dados):
            if item.get(id_campo) == id_valor:
                dados[i].update(novos_dados)
                self.salvar(dados)
                return True
        return False

    def buscar(self, id_campo: str, id_valor: Any) -> Optional[dict]:
        for item in self.carregar():
            if item.get(id_campo) == id_valor:
                return item
        return None

    def filtrar(self, predicado: Callable[[dict], bool]) -> List[dict]:
        return [item for item in self.carregar() if predicado(item)]

    def remover(self, id_campo: str, id_valor: Any) -> bool:
        dados = self.carregar()
        antes = len(dados)
        dados = [d for d in dados if d.get(id_campo) != id_valor]
        if len(dados) < antes:
            self.salvar(dados)
            return True
        return False

    def contar(self) -> int:
        return len(self.carregar())
