"""Testes automatizados. Execute com:  python -m unittest -v"""
import tempfile
import unittest
from pathlib import Path

from tarefas import GerenciadorTarefas


class TestGerenciadorTarefas(unittest.TestCase):
    def setUp(self):
        # Cada teste usa um arquivo temporário, sem mexer nos seus dados reais
        self.pasta = tempfile.TemporaryDirectory()
        self.arquivo = Path(self.pasta.name) / "teste.json"
        self.g = GerenciadorTarefas(self.arquivo)

    def tearDown(self):
        self.pasta.cleanup()

    def test_adicionar_tarefa(self):
        tarefa = self.g.adicionar("Estudar Python", "alta")
        self.assertEqual(tarefa.id, 1)
        self.assertEqual(len(self.g.listar()), 1)

    def test_titulo_vazio_gera_erro(self):
        with self.assertRaises(ValueError):
            self.g.adicionar("   ")

    def test_prioridade_invalida_gera_erro(self):
        with self.assertRaises(ValueError):
            self.g.adicionar("Algo", "urgentissima")

    def test_concluir_e_filtrar(self):
        self.g.adicionar("Tarefa 1")
        self.g.adicionar("Tarefa 2")
        self.g.concluir(1)
        self.assertEqual(len(self.g.listar("concluidas")), 1)
        self.assertEqual(len(self.g.listar("pendentes")), 1)

    def test_remover_tarefa(self):
        self.g.adicionar("Tarefa 1")
        self.g.remover(1)
        self.assertEqual(self.g.listar(), [])

    def test_id_inexistente_gera_erro(self):
        with self.assertRaises(ValueError):
            self.g.concluir(99)

    def test_dados_persistem_no_arquivo(self):
        self.g.adicionar("Salvar isso")
        novo = GerenciadorTarefas(self.arquivo)  # reabre o arquivo
        self.assertEqual(novo.listar()[0].titulo, "Salvar isso")

    def test_estatisticas(self):
        self.g.adicionar("A")
        self.g.adicionar("B")
        self.g.concluir(1)
        self.assertEqual(self.g.estatisticas()["percentual"], 50.0)


if __name__ == "__main__":
    unittest.main()
