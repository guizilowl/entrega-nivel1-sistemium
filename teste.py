from core.gerenciador import GerenciadorDeTarefas
import os

def executar_testes():
    print("Iniciando bateria de testes...\n")
    
    # Preparação: isola o banco de dados de teste
    app = GerenciadorDeTarefas()
    app.ARQUIVO_DADOS = "teste_simples.json"
    app.tarefas = [] 
    
    try:
        # Teste 1: Adição
        print("Testando adição de tarefa...")
        id_criado = app.adicionar("Estudar Python", "Nível 1")
        assert len(app.tarefas) == 1, "Falha: A lista deveria ter 1 item."
        assert app.tarefas[0]["titulo"] == "Estudar Python", "Falha: Título incorreto."
        print("[✓] Adição funcionando.\n")
        
        # Teste 2: Remoção
        print("Testando conclusão de tarefa...")
        app.concluir(id_criado)
        assert len(app.tarefas) == 0, "Falha: A lista deveria estar vazia."
        print("[✓] Conclusão funcionando.\n")
        
        print("Todos os testes básicos foram aprovados.")
    
    finally:
        # Limpeza do ambiente de testes
        if os.path.exists("teste_simples.json"):
            os.remove("teste_simples.json")

if __name__ == "__main__":
    executar_testes()