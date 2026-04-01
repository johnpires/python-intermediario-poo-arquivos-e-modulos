"""Serviço de gerenciamento do acervo."""
from typing import List, Optional

from ..models.item import ItemAcervo, ITEM_FACTORY
from ..storage.json_storage import JSONStorage


class AcervoService:
    """Gerencia operações sobre o acervo da biblioteca."""

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def adicionar(self, item: ItemAcervo) -> None:
        self.storage.adicionar(item.to_dict())
        print(f"✓ '{item.titulo}' adicionado ao acervo (ID: {item.id})")

    def buscar_por_id(self, item_id: str) -> Optional[ItemAcervo]:
        data = self.storage.buscar("id", item_id)
        if data and data.get("tipo") in ITEM_FACTORY:
            return ITEM_FACTORY[data["tipo"]](data)
        return None

    def buscar_por_titulo(self, termo: str) -> List[ItemAcervo]:
        resultados = self.storage.filtrar(
            lambda d: termo.lower() in d.get("titulo", "").lower()
        )
        return [ITEM_FACTORY[d["tipo"]](d) for d in resultados if d.get("tipo") in ITEM_FACTORY]

    def listar_disponiveis(self) -> List[ItemAcervo]:
        disponiveis = self.storage.filtrar(lambda d: d.get("disponivel", True))
        return [ITEM_FACTORY[d["tipo"]](d) for d in disponiveis if d.get("tipo") in ITEM_FACTORY]

    def listar_todos(self) -> List[ItemAcervo]:
        todos = self.storage.carregar()
        return [ITEM_FACTORY[d["tipo"]](d) for d in todos if d.get("tipo") in ITEM_FACTORY]

    def marcar_indisponivel(self, item_id: str) -> bool:
        return self.storage.atualizar("id", item_id, {"disponivel": False})

    def marcar_disponivel(self, item_id: str) -> bool:
        return self.storage.atualizar("id", item_id, {"disponivel": True})

    def remover(self, item_id: str) -> bool:
        removido = self.storage.remover("id", item_id)
        if removido:
            print(f"✓ Item {item_id} removido do acervo")
        return removido

    def estatisticas(self) -> dict:
        todos = self.storage.carregar()
        total = len(todos)
        disponiveis = sum(1 for d in todos if d.get("disponivel", True))
        por_tipo: dict = {}
        for d in todos:
            tipo = d.get("tipo", "DESCONHECIDO")
            por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
        return {
            "total": total,
            "disponiveis": disponiveis,
            "emprestados": total - disponiveis,
            "por_tipo": por_tipo,
        }
