"""Interface de linha de comando da Biblioteca."""
import os

from ..models.item import Livro, Revista, DVD
from ..services.acervo_service import AcervoService
from ..services.emprestimo_service import EmprestimoService


def limpar():
    os.system("clear" if os.name != "nt" else "cls")


def cabecalho():
    print("=" * 55)
    print("         📚  SISTEMA DE GERENCIAMENTO DE BIBLIOTECA")
    print("=" * 55)


def menu_principal() -> str:
    print("\n  [1] Acervo")
    print("  [2] Empréstimos")
    print("  [3] Relatórios")
    print("  [0] Sair")
    return input("\n  Escolha: ").strip()


def menu_acervo(acervo: AcervoService):
    while True:
        print("\n--- ACERVO ---")
        print("[1] Listar todos  [2] Buscar por título")
        print("[3] Adicionar livro  [4] Listar disponíveis  [0] Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            itens = acervo.listar_todos()
            if not itens:
                print("Acervo vazio.")
            for item in itens:
                print(f"  [{item.id}] {item}")

        elif opcao == "2":
            termo = input("Termo de busca: ").strip()
            resultados = acervo.buscar_por_titulo(termo)
            if not resultados:
                print("Nenhum resultado.")
            for item in resultados:
                print(f"  [{item.id}] {item}")

        elif opcao == "3":
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            isbn = input("ISBN: ").strip()
            try:
                ano = int(input("Ano: ").strip())
                livro = Livro(titulo, autor, isbn, ano)
                acervo.adicionar(livro)
            except ValueError as e:
                print(f"Erro: {e}")

        elif opcao == "4":
            disponiveis = acervo.listar_disponiveis()
            if not disponiveis:
                print("Nenhum item disponível.")
            for item in disponiveis:
                print(f"  [{item.id}] {item}")

        elif opcao == "0":
            break


def menu_emprestimos(emprestimos: EmprestimoService, acervo: AcervoService):
    while True:
        print("\n--- EMPRÉSTIMOS ---")
        print("[1] Novo  [2] Devolver  [3] Ver ativos  [4] Em atraso  [0] Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            disponiveis = acervo.listar_disponiveis()
            if not disponiveis:
                print("Nenhum item disponível para empréstimo.")
                continue
            print("\nItens disponíveis:")
            for item in disponiveis:
                print(f"  [{item.id}] {item.titulo} ({item.tipo()})")
            item_id = input("\nID do item: ").strip()
            usuario = input("Nome do usuário: ").strip()
            try:
                emprestimos.realizar(item_id, usuario)
            except ValueError as e:
                print(f"Erro: {e}")

        elif opcao == "2":
            ativos = emprestimos.listar_ativos()
            if not ativos:
                print("Nenhum empréstimo ativo.")
                continue
            print("\nEmpréstimos ativos:")
            for e in ativos:
                print(f"  [{e['id']}] {e['item_titulo']} → {e['usuario']}")
            emp_id = input("\nID do empréstimo: ").strip()
            try:
                emprestimos.devolver(emp_id)
            except ValueError as e:
                print(f"Erro: {e}")

        elif opcao == "3":
            ativos = emprestimos.listar_ativos()
            if not ativos:
                print("Nenhum empréstimo ativo.")
            for e in ativos:
                print(
                    f"  [{e['id']}] {e['item_titulo']} → {e['usuario']} "
                    f"(prazo: {e['data_prevista_devolucao'][:10]})"
                )

        elif opcao == "4":
            em_atraso = emprestimos.listar_em_atraso()
            if not em_atraso:
                print("Nenhum empréstimo em atraso! ✓")
            for e in em_atraso:
                print(f"  ⚠️  [{e['id']}] {e['item_titulo']} → {e['usuario']} (atrasado!)")

        elif opcao == "0":
            break


def menu_relatorios(acervo: AcervoService, emprestimos: EmprestimoService):
    print("\n--- RELATÓRIO ---")
    stats = acervo.estatisticas()
    print(f"Total no acervo: {stats['total']}")
    print(f"  Disponíveis: {stats['disponiveis']}")
    print(f"  Emprestados: {stats['emprestados']}")
    print("  Por tipo:")
    for tipo, qtd in stats['por_tipo'].items():
        print(f"    {tipo}: {qtd}")
    print(f"\nEmpréstimos ativos: {len(emprestimos.listar_ativos())}")
    print(f"Em atraso: {len(emprestimos.listar_em_atraso())}")
    input("\nPressione Enter para continuar...")
