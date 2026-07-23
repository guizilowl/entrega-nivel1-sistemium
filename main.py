import os
from core.gerenciador import GerenciadorDeTarefas


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def iniciar_sistema():
    app = GerenciadorDeTarefas()

    while True:
        limpar_tela()
        print("--- SISTEMA DE TAREFAS ---")
        for t in app.tarefas:
            print(f"[{t['id']}] {t['titulo']} - {t['legenda']}")

        print("\n1. Nova | 2. Concluir | 3. Sair")
        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                t = input("Título: ")
                l = input("Legenda: ")
                if not t.strip():
                    raise ValueError("O título não pode ser vazio.")
                app.adicionar(t, l)

            elif opcao == "2":
                try:
                    id_t = int(input("ID para concluir: "))
                except ValueError:
                    raise ValueError("O ID deve ser um número inteiro.")
                app.concluir(id_t)

            elif opcao == "3":
                break

            else:
                raise ValueError("Opção inválida. Escolha 1, 2 ou 3.")

        except KeyError:
            input("Erro: ID não encontrado. Pressione ENTER para continuar.")
        except Exception as e:
            input(f"Erro: {e}. Pressione ENTER para continuar.")


if __name__ == "__main__":
    iniciar_sistema()