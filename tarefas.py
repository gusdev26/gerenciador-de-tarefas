"""Lógica do gerenciador de tarefas (sem interface com o usuário).

Separar a lógica da interface facilita testar e reaproveitar o código.
"""
import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path

PRIORIDADES = ("baixa", "media", "alta")


@dataclass
class Tarefa:
    """Representa uma tarefa. O @dataclass cria o __init__ automaticamente."""
    id: int
    titulo: str
    prioridade: str = "media"
    concluida: bool = False
    criada_em: str = ""


class GerenciadorTarefas:
    """Cria, lista, conclui e remove tarefas, salvando tudo em um arquivo JSON."""

    def __init__(self, arquivo="tarefas.json"):
        self.arquivo = Path(arquivo)
        self.tarefas = []
        self.carregar()

    # ---------- Persistência ----------
    def carregar(self):
        """Lê as tarefas do arquivo. Se não existir, começa vazio."""
        if not self.arquivo.exists():
            self.tarefas = []
            return
        with open(self.arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)
        self.tarefas = [Tarefa(**item) for item in dados]

    def salvar(self):
        """Grava todas as tarefas no arquivo."""
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump([asdict(t) for t in self.tarefas], f,
                      ensure_ascii=False, indent=2)

    # ---------- Operações (CRUD) ----------
    def _proximo_id(self):
        return max((t.id for t in self.tarefas), default=0) + 1

    def _buscar(self, id_tarefa):
        for tarefa in self.tarefas:
            if tarefa.id == id_tarefa:
                return tarefa
        raise ValueError(f"Tarefa com id {id_tarefa} não encontrada.")

    def adicionar(self, titulo, prioridade="media"):
        titulo = titulo.strip()
        if not titulo:
            raise ValueError("O título não pode ficar vazio.")
        if prioridade not in PRIORIDADES:
            raise ValueError(f"Prioridade deve ser uma de: {', '.join(PRIORIDADES)}.")
        tarefa = Tarefa(
            id=self._proximo_id(),
            titulo=titulo,
            prioridade=prioridade,
            criada_em=datetime.now().strftime("%d/%m/%Y %H:%M"),
        )
        self.tarefas.append(tarefa)
        self.salvar()
        return tarefa

    def listar(self, filtro="todas"):
        """filtro: 'todas', 'pendentes' ou 'concluidas'."""
        if filtro == "pendentes":
            return [t for t in self.tarefas if not t.concluida]
        if filtro == "concluidas":
            return [t for t in self.tarefas if t.concluida]
        return list(self.tarefas)

    def concluir(self, id_tarefa):
        tarefa = self._buscar(id_tarefa)
        tarefa.concluida = True
        self.salvar()
        return tarefa

    def remover(self, id_tarefa):
        tarefa = self._buscar(id_tarefa)
        self.tarefas.remove(tarefa)
        self.salvar()

    def estatisticas(self):
        total = len(self.tarefas)
        feitas = len(self.listar("concluidas"))
        percentual = (feitas / total * 100) if total else 0
        return {"total": total, "concluidas": feitas,
                "pendentes": total - feitas, "percentual": round(percentual, 1)}
