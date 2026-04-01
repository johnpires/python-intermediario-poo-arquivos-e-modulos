"""Serviço de gerenciamento de empréstimos."""
import uuid
from datetime import datetime, timedelta
from typing import List, Optional

from .acervo_service import AcervoService
from ..storage.json_storage import JSONStorage


class EmprestimoService:
    """Gerencia empréstimos e devoluções da biblioteca."""

    def __init__(self, acervo_service: AcervoService, storage: JSONStorage, prazo_dias: int = 14):
        self.acervo = acervo_service
        self.storage = storage
        self.prazo_dias = prazo_dias

    def realizar(self, item_id: str, usuario_nome: str) -> dict:
        item = self.acervo.buscar_por_id(item_id)
        if not item:
            raise ValueError(f"Item com ID '{item_id}' não encontrado no acervo")
        if not item.disponivel:
            raise ValueError(f"'{item.titulo}' já está emprestado no momento")

        agora = datetime.now()
        emprestimo = {
            "id": str(uuid.uuid4())[:8],
            "item_id": item_id,
            "item_titulo": item.titulo,
            "item_tipo": item.tipo(),
            "usuario": usuario_nome,
            "data_emprestimo": agora.isoformat(),
            "data_prevista_devolucao": (agora + timedelta(days=self.prazo_dias)).isoformat(),
            "data_devolucao": None,
        }

        self.storage.adicionar(emprestimo)
        self.acervo.marcar_indisponivel(item_id)

        print(f"✓ Empréstimo #{emprestimo['id']}: '{item.titulo}' → {usuario_nome}")
        print(f"  Prazo: {emprestimo['data_prevista_devolucao'][:10]}")
        return emprestimo

    def devolver(self, emprestimo_id: str) -> None:
        emp = self.storage.buscar("id", emprestimo_id)
        if not emp:
            raise ValueError(f"Empréstimo #{emprestimo_id} não encontrado")
        if emp.get("data_devolucao"):
            raise ValueError(f"O item '{emp['item_titulo']}' já foi devolvido anteriormente")

        self.storage.atualizar("id", emprestimo_id, {"data_devolucao": datetime.now().isoformat()})
        self.acervo.marcar_disponivel(emp["item_id"])

        print(f"✓ '{emp['item_titulo']}' devolvido por {emp['usuario']}")

    def listar_ativos(self) -> List[dict]:
        return self.storage.filtrar(lambda e: e.get("data_devolucao") is None)

    def listar_em_atraso(self) -> List[dict]:
        agora = datetime.now()
        ativos = self.listar_ativos()
        return [
            e for e in ativos
            if datetime.fromisoformat(e["data_prevista_devolucao"]) < agora
        ]

    def historico_usuario(self, usuario_nome: str) -> List[dict]:
        return self.storage.filtrar(
            lambda e: e.get("usuario", "").lower() == usuario_nome.lower()
        )

    def buscar_por_id(self, emprestimo_id: str) -> Optional[dict]:
        return self.storage.buscar("id", emprestimo_id)
