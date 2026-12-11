# Gerenciador de Tarefas (Python)

Aplicação de linha de comando para organizar tarefas do dia a dia, com prioridades, filtros e estatísticas de progresso. Os dados ficam salvos em um arquivo JSON, então nada se perde ao fechar o programa.

## Funcionalidades
- Adicionar tarefas com prioridade (baixa, média ou alta)
- Listar todas, pendentes ou concluídas
- Concluir e remover tarefas
- Ver estatísticas de progresso (% concluído)
- Persistência de dados em JSON
- Validação de entradas e tratamento de erros
- Testes automatizados com `unittest`

## Tecnologias
Python 3.9+ (apenas biblioteca padrão: `json`, `dataclasses`, `pathlib`, `datetime`, `unittest`)

## Como executar
```bash
git clone https://github.com/gusdev26/gerenciador-de-tarefas.git
cd gerenciador-de-tarefas
python main.py
```

## Como rodar os testes
```bash
python -m unittest -v
```

## Estrutura do projeto
```
├── main.py            # interface de terminal (menu)
├── tarefas.py         # lógica do sistema (classe GerenciadorTarefas)
├── test_tarefas.py    # testes automatizados
└── README.md
```

## Decisões de projeto
- **Lógica separada da interface**: `tarefas.py` não usa `input()`/`print()`, o que facilita testar e trocar a interface depois (ex.: web ou app).
- **Dataclass** para representar a tarefa, deixando o código mais limpo.
- **Testes isolados** usando arquivos temporários, sem afetar os dados reais.

## Próximos passos
- [ ] Data limite e lembretes
- [ ] Interface web com Flask
- [ ] Banco de dados SQLite

## Autor
**Gustavo Sena **: [LinkedIn](https://linkedin.com/in/GustavoASL) · [GitHub](gusdev26)
