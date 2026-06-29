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
                id_t = int(input("ID para remover: "))
                app.concluir(id_t)
            elif opcao == "3":
                break
        except Exception as e:
            input(f"Erro: {e}. Pressione ENTER para continuar.")

if __name__ == "__main__":
    iniciar_sistema()