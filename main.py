"""Interface de terminal do Gerenciador de Tarefas.

Execute com:  python main.py
"""
#projeto para portfolio estacio 
from tarefas import GerenciadorTarefas, PRIORIDADES

MENU = """
===== GERENCIADOR DE TAREFAS =====
1 - Adicionar tarefa
2 - Listar todas
3 - Listar pendentes
4 - Listar concluídas
5 - Concluir tarefa
6 - Remover tarefa
7 - Ver estatísticas0
0 - Sair
"""


def mostrar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    for t in tarefas:
        status = "[x]" if t.concluida else "[ ]"
        print(f"{status} #{t.id} {t.titulo}  (prioridade: {t.prioridade} | criada em {t.criada_em})")


def ler_id():
    try:
        return int(input("Digite o id da tarefa: "))
    except ValueError:
        print("Id inválido, digite um número.")
        return None


def main():
    gerenciador = GerenciadorTarefas()

    while True:
        print(MENU)
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                titulo = input("Título da tarefa: ")
                prioridade = input(f"Prioridade ({'/'.join(PRIORIDADES)}) [media]: ").strip() or "media"
                tarefa = gerenciador.adicionar(titulo, prioridade)
                print(f"Tarefa #{tarefa.id} adicionada!")
            elif opcao == "2":
                mostrar(gerenciador.listar("todas"))
            elif opcao == "3":
                mostrar(gerenciador.listar("pendentes"))
            elif opcao == "4":
                mostrar(gerenciador.listar("concluidas"))
            elif opcao == "5":
                id_tarefa = ler_id()
                if id_tarefa is not None:
                    gerenciador.concluir(id_tarefa)
                    print("Tarefa concluída!")
            elif opcao == "6":
                id_tarefa = ler_id()
                if id_tarefa is not None:
                    gerenciador.remover(id_tarefa)
                    print("Tarefa removida!")
            elif opcao == "7":
                e = gerenciador.estatisticas()
                print(f"Total: {e['total']} | Concluídas: {e['concluidas']} | "
                      f"Pendentes: {e['pendentes']} | Progresso: {e['percentual']}%")
            elif opcao == "0":
                print("Até a próxima!")
                break
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
