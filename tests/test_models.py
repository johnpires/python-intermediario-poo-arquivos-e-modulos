"""Testes unitários para os modelos."""
import unittest
from src.models.item import Livro, Revista, DVD
from src.models.usuario import UsuarioComum, UsuarioPesquisador


class TestLivro(unittest.TestCase):
    def setUp(self):
        self.livro = Livro("Clean Code", "Robert Martin", "978-01", 2008)

    def test_disponivel_por_padrao(self):
        self.assertTrue(self.livro.disponivel)

    def test_tipo_correto(self):
        self.assertEqual(self.livro.tipo(), "LIVRO")

    def test_to_dict_contem_campos(self):
        d = self.livro.to_dict()
        self.assertEqual(d["titulo"], "Clean Code")
        self.assertEqual(d["autor"], "Robert Martin")
        self.assertEqual(d["tipo"], "LIVRO")

    def test_from_dict_roundtrip(self):
        d = self.livro.to_dict()
        recuperado = Livro.from_dict(d)
        self.assertEqual(self.livro.titulo, recuperado.titulo)
        self.assertEqual(self.livro.autor, recuperado.autor)
        self.assertEqual(self.livro.isbn, recuperado.isbn)

    def test_marcar_indisponivel(self):
        self.livro.disponivel = False
        self.assertFalse(self.livro.disponivel)

    def test_str_contem_titulo(self):
        self.assertIn("Clean Code", str(self.livro))

    def test_str_contem_status(self):
        self.assertIn("Disponível", str(self.livro))


class TestUsuarioComum(unittest.TestCase):
    def setUp(self):
        self.usuario = UsuarioComum("Ana", "ana@email.com")

    def test_limite_3(self):
        self.assertEqual(self.usuario.limite_emprestimos, 3)

    def test_pode_pegar_inicialmente(self):
        self.assertTrue(self.usuario.pode_pegar)

    def test_registrar_emprestimo(self):
        self.usuario.registrar_emprestimo("item-001")
        self.assertIn("item-001", self.usuario.emprestimos_ativos)

    def test_nao_pode_exceder_limite(self):
        for i in range(3):
            self.usuario.registrar_emprestimo(f"item-{i:03d}")
        self.assertFalse(self.usuario.pode_pegar)
        with self.assertRaises(ValueError):
            self.usuario.registrar_emprestimo("item-extra")

    def test_registrar_devolucao(self):
        self.usuario.registrar_emprestimo("item-001")
        self.usuario.registrar_devolucao("item-001")
        self.assertNotIn("item-001", self.usuario.emprestimos_ativos)


class TestUsuarioPesquisador(unittest.TestCase):
    def setUp(self):
        self.pesquisador = UsuarioPesquisador("Dr. Silva", "silva@univ.br", "Computação Quântica")

    def test_limite_10(self):
        self.assertEqual(self.pesquisador.limite_emprestimos, 10)

    def test_area_pesquisa(self):
        self.assertEqual(self.pesquisador.area_pesquisa, "Computação Quântica")


if __name__ == "__main__":
    unittest.main(verbosity=2)
