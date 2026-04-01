"""Ponto de entrada do Sistema de Gerenciamento de Biblioteca."""
import os
from pathlib import Path

from dotenv import load_dotenv

from src.storage.json_storage import JSONStorage
from src.services.acervo_service import AcervoService
from src.services.emprestimo_service import EmprestimoService
from src.ui.cli import cabecalho, menu_principal, menu_acervo, menu_emprestimos, menu_relatorios
from src.models.item import Livro, Revista, DVD

load_dotenv()

PRAZO_EMPRESTIMO = int(os.getenv("PRAZO_EMPRESTIMO", "14"))
DATA_DIR = Path("data")


def popular_dados_exemplo(acervo: AcervoService):
    """Insere dados de exemplo se o acervo estiver vazio."""
    if acervo.listar_todos():
        return

    print("Inserindo dados de exemplo...")
    acervo.adicionar(Livro("Clean Code", "Robert C. Martin", "978-0132350884", 2008))
    acervo.adicionar(Livro("Python Fluente", "Luciano Ramalho", "978-1492056355", 2022))
    acervo.adicionar(Livro("O Programador Pragmático", "Andrew Hunt", "978-8577807413", 2019))
    acervo.adicionar(Revista("Python Magazine", "Editora DevMag", 42, 2024))
    acervo.adicionar(Revista("MIT Technology Review", "MIT", 18, 2023))
    acervo.adicionar(DVD("Python para Todos - Curso Completo", "Guido van Rossum", 480, 2022))
    print("Dados de exemplo inseridos!\n")


def main():
    # Injeção de dependências
    acervo_storage = JSONStorage(str(DATA_DIR / "acervo.json"))
    emprestimo_storage = JSONStorage(str(DATA_DIR / "emprestimos.json"))

    acervo_service = AcervoService(acervo_storage)
    emprestimo_service = EmprestimoService(acervo_service, emprestimo_storage, PRAZO_EMPRESTIMO)

    popular_dados_exemplo(acervo_service)

    while True:
        cabecalho()
        opcao = menu_principal()

        if opcao == "1":
            menu_acervo(acervo_service)
        elif opcao == "2":
            menu_emprestimos(emprestimo_service, acervo_service)
        elif opcao == "3":
            menu_relatorios(acervo_service, emprestimo_service)
        elif opcao == "0":
            print("\nAté logo! 📚")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
