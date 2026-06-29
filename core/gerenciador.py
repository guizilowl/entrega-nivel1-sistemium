import json
import os

class GerenciadorDeTarefas:
    ARQUIVO_DADOS = "tarefas.json"

    def __init__(self):
        self.tarefas = []
        self._carregar_do_disco()

    def _carregar_do_disco(self):
        if not os.path.exists(self.ARQUIVO_DADOS):
            return
        try:
            with open(self.ARQUIVO_DADOS, "r", encoding="utf-8") as f:
                dados = json.load(f)
                self.tarefas = dados if isinstance(dados, list) else []
        except (json.JSONDecodeError, IOError):
            self.tarefas = []

    def _salvar_no_disco(self):
        temp_file = f"{self.ARQUIVO_DADOS}.tmp"
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(self.tarefas, f, indent=4, ensure_ascii=False)
        os.replace(temp_file, self.ARQUIVO_DADOS)

    def adicionar(self, titulo, legenda=""):
        novo_id = max((t["id"] for t in self.tarefas), default=0) + 1
        self.tarefas.append({"id": novo_id, "titulo": titulo, "legenda": legenda})
        self._salvar_no_disco()
        return novo_id

    def concluir(self, id_tarefa):
        for i, tarefa in enumerate(self.tarefas):
            if tarefa["id"] == id_tarefa:
                del self.tarefas[i]
                self._salvar_no_disco()
                return True
        raise KeyError("ID não encontrado.")