# Gerenciador de Tarefas

## Objetivo
Projeto desenvolvido para consolidar os fundamentos de programação Back-End em Python, aplicando princípios de arquitetura de software, persistência de dados e testes automatizados.

## Funcionalidades
* **Adicionar Tarefa:** Criação de itens com título e legenda descritiva.
* **Listagem:** Visualização centralizada das tarefas pendentes.
* **Conclusão:** Remoção lógica e física de itens via identificador único (ID).
* **Persistência:** Salvamento automático de dados em formato JSON.
* **Validação:** Tratamento de entradas vazias e tipos de dados inválidos.
* **Testes:** Bateria de testes básicos para validação do motor lógico.

## Tecnologias
* **Linguagem:** Python 3 (Standard Library)
* **Persistência:** JSON (Escrita atômica)

## Estrutura do Projeto
```text
projeto/
├── core/
│   ├── __init__.py      # Módulo de pacote
│   └── gerenciador.py   # Regras de negócio e persistência
├── main.py              # Interface de terminal (Controller)
├── testes.py            # Bateria de testes automatizados
└── README.md            # Documentação

Como Executar

No terminal, dentro da pasta raiz do projeto:
Bash

# Executar o sistema principal
python main.py

Como Executar os Testes

Para validar a integridade da lógica de negócios:
Bash

python testes.py

Conceitos Praticados

    Fundamentos: Variáveis, tipos de dados, condicionais, laços e funções.

    Estruturas de Dados: Listas e dicionários para manipulação de coleções.

    Boas Práticas: Organização de arquivos, modularização, encapsulamento e tratamento de erros (try/except).

    Orientação a Objetos (POO): Criação de classes e métodos para abstração de dados.

    Engenharia: Escrita atômica para prevenção de corrupção de arquivos e testes automatizados via assert.

Aprendizados

Durante o projeto, foi praticada a separação de responsabilidades (Separação de Preocupações), onde a lógica de dados (core/) é isolada da interface visual (main.py). Este padrão garante escalabilidade e facilidade na manutenção do código.
