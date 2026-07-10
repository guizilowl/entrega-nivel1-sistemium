# Gerenciador de Tarefas — 25 Perguntas sobre Estrutura e Comandos

> Perguntas focadas nos comandos e trechos específicos do código (não nas regras de negócio em si). Pensadas para você testar se entendeu o "porquê" de cada linha, não só o "o quê".

---

## `main.py`

1. Na função `limpar_tela()`, o que exatamente `os.name` retorna, e por que o código compara com `'nt'` em vez de comparar com `'windows'`?

2. Explique o que faz esta linha e por que ela é escrita nessa ordem (ternário):
   ```python
   os.system('cls' if os.name == 'nt' else 'clear')
   ```

3. Por que `app = GerenciadorDeTarefas()` fica **fora** do `while True`? O que aconteceria se essa linha estivesse **dentro** do loop?

4. O que `while True` faz, e qual comando dentro do loop é o único responsável por encerrá-lo?

5. Na linha `for t in app.tarefas:`, o que é `t` em cada iteração — um número, uma string ou outra coisa? Como você sabe disso pelo resto do código?

6. O que o f-string abaixo está fazendo, e por que ele é preferível a concatenar com `+`?
   ```python
   print(f"[{t['id']}] {t['titulo']} - {t['legenda']}")
   ```

7. Qual é a diferença entre o `try/except` mais externo (que envolve todo o `if/elif/else`) e o `try/except` mais interno (dentro da opção `"2"`)? Por que os dois existem ao mesmo tempo?

8. O que o comando `raise ValueError("O título não pode ser vazio.")` faz de fato? Ele imprime algo na tela imediatamente?

9. Por que o código usa `if not t.strip():` em vez de `if t == "":`? O que `.strip()` está resolvendo?

10. No trecho abaixo, por que o `except ValueError` interno **relança** um novo `ValueError` em vez de simplesmente deixar o erro original subir sozinho?
    ```python
    try:
        id_t = int(input("ID para concluir: "))
    except ValueError:
        raise ValueError("O ID deve ser um número inteiro.")
    ```

11. Qual comando faz o programa sair do loop quando o usuário escolhe a opção `"3"`?

12. Por que o `except KeyError:` está posicionado **antes** do `except Exception as e:`? O que aconteceria se a ordem fosse invertida?

13. O que `except Exception as e:` captura que os `except` anteriores não capturam?

14. Na linha `input(f"Erro: {e}. Pressione ENTER para continuar.")`, para que serve o `input()` aqui, já que o valor digitado pelo usuário não é usado em lugar nenhum?

15. O que a variável `__name__` contém quando você roda `python main.py` diretamente, e o que ela conteria se `main.py` fosse importado por outro arquivo?

16. Por que colocar `iniciar_sistema()` dentro de `if __name__ == "__main__":` em vez de chamá-la solta no final do arquivo?

---

## `teste.py`

17. O que exatamente está sendo sobrescrito nesta linha, e por quê?
    ```python
    app.ARQUIVO_DADOS = "teste_simples.json"
    ```

18. Por que `app.tarefas = []` é necessário mesmo depois de trocar o `ARQUIVO_DADOS`?

19. O que o comando `assert` faz quando a condição é verdadeira? E quando é falsa?

20. Nesta linha, o que exatamente está sendo comparado, e o que aconteceria se `adicionar()` não retornasse o ID da nova tarefa?
    ```python
    id_criado = app.adicionar("Estudar Python", "Nível 1")
    ```

21. Qual é a diferença entre colocar o código de limpeza dentro de um `finally` versus colocá-lo direto depois do bloco `try`, sem `finally`?

22. O que `os.path.exists("teste_simples.json")` verifica, e por que essa checagem é feita antes de `os.remove(...)`?

23. Se o `assert` da linha 1 falhar, o código dentro do `finally` ainda é executado? Por quê?

---

## Estrutura geral / imports

24. No topo de `main.py` e `teste.py`, temos:
    ```python
    from core.gerenciador import GerenciadorDeTarefas
    ```
    Para esse `import` funcionar, o que precisa existir dentro da pasta `core/`, além do arquivo `gerenciador.py`?

25. Qual comando (ou combinação de comandos) você usaria para rodar os testes de `teste.py` a partir do terminal, e por que isso é diferente de simplesmente abrir o arquivo em um editor?

---

*Quer que eu monte um gabarito com as respostas de cada pergunta, ou prefere tentar responder primeiro e eu corrijo depois?*
