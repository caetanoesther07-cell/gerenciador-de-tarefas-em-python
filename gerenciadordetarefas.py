import json
import os
import uuid


class GerenciadorTarefas:
    def __init__(self, arquivo="tarefas.json"):
        self.arquivo = arquivo
        self.tarefas = self.carregar()

    # =========================
    # PERSISTÊNCIA
    # =========================
    def carregar(self):
        if not os.path.exists(self.arquivo):
            return []

        with open(self.arquivo, "r", encoding="utf-8") as f:
            return json.load(f)

    def salvar(self):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(self.tarefas, f, indent=4, ensure_ascii=False)

    # =========================
    # CRUD
    # =========================
    def criar(self, titulo, descricao):
        tarefa = {
            "id": str(uuid.uuid4()),
            "titulo": titulo,
            "descricao": descricao,
            "concluida": False
        }
        self.tarefas.append(tarefa)
        self.salvar()
        print("✅ Tarefa criada!")

    def listar(self):
        if not self.tarefas:
            print("⚠️ Nenhuma tarefa.")
            return

        print("\n📋 TAREFAS")
        for t in self.tarefas:
            status = "✔️" if t["concluida"] else "❌"
            print(f'ID: {t["id"][:8]} | {t["titulo"]} | {status}')
            print(f'Descrição: {t["descricao"]}\n')

    def atualizar(self, id_tarefa):
        for t in self.tarefas:
            if t["id"].startswith(id_tarefa):
                print("Deixe vazio para manter o valor atual")

                novo_titulo = input("Novo título: ")
                nova_desc = input("Nova descrição: ")

                if novo_titulo:
                    t["titulo"] = novo_titulo
                if nova_desc:
                    t["descricao"] = nova_desc

                status = input("Concluída? (s/n): ").lower()
                if status in ["s", "n"]:
                    t["concluida"] = status == "s"

                self.salvar()
                print("✏️ Atualizada!")
                return

        print("❌ ID não encontrado.")

    def deletar(self, id_tarefa):
        for t in self.tarefas:
            if t["id"].startswith(id_tarefa):
                self.tarefas.remove(t)
                self.salvar()
                print("🗑️ Removida!")
                return

        print("❌ ID não encontrado.")


# =========================
# INTERFACE (CLI)
# =========================
def menu():
    app = GerenciadorTarefas()

    while True:
        print("\n==== MENU ====")
        print("1 - Criar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Deletar")
        print("5 - Sair")

        op = input("Escolha: ")

        if op == "1":
            titulo = input("Título: ")
            descricao = input("Descrição: ")
            app.criar(titulo, descricao)

        elif op == "2":
            app.listar()

        elif op == "3":
            id_tarefa = input("ID (primeiros caracteres): ")
            app.atualizar(id_tarefa)

        elif op == "4":
            id_tarefa = input("ID (primeiros caracteres): ")
            app.deletar(id_tarefa)

        elif op == "5":
            print("Saindo...")
            break

        else:
            print("⚠️ Opção inválida!")


if __name__ == "__main__":
    menu()