from tkinter import *  
from tkinter import messagebox
from PIL import Image, ImageTk
import os

# Tela usada pelo bibliotecário para adicionar livros ao sistema
class PaginaAdicionarLivro(Frame):
    def __init__(self, master):
        super().__init__(master, bg="#d3d3d3")
        self.master = master

        # Logo
        try:
            img = Image.open("logo.png")
            img = img.resize((80, 80))
            self.logo_img = ImageTk.PhotoImage(img)
            Label(self, image=self.logo_img, bg="#d3d3d3").place(x=30, y=20)
        except:
            Label(self, text="[Logo]", font=("Arial", 20, "bold"), bg="#d3d3d3").place(x=30, y=20)

        # Título da página
        Label(self, text="Adicionar Livro", font=("Arial", 20, "bold"), bg="#d3d3d3").pack(pady=(30, 0))
        Label(self, text="Preencha todos os campos", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # Campos de entrada
        self.campo_titulo = self.criar_campo_simples("Título:")
        self.campo_autor = self.criar_campo_simples("Autor:")
        self.campo_ano, self.campo_genero = self.criar_campo_duplo("Ano:", "Gênero:")

        # Botão para adicionar o livro
        Button(self, text="Adicionar", width=15, height=2, bg="#837b65", fg="white",
               command=self.salvar_livro).pack(pady=15)

        # Botão para voltar para o menu do bibliotecário
        Button(self, text="Sair", width=10, bg="#444", fg="white",
               command=lambda: master.mostrar_tela("PaginaBibliotecario")).pack()

    # Cria um campo de texto com uma label acima
    def criar_campo_simples(self, texto):
        Label(self, text=texto, bg="#d3d3d3", anchor="w").pack(pady=(10, 0))
        entrada = Entry(self, width=40)
        entrada.pack()
        return entrada

    # Cria dois campos na mesma linha (por exemplo: ano e gênero)
    def criar_campo_duplo(self, texto1, texto2):
        frame = Frame(self, bg="#d3d3d3")
        frame.pack(pady=10)

        Label(frame, text=texto1, bg="#d3d3d3").pack(side="left")
        entrada1 = Entry(frame, width=10)
        entrada1.pack(side="left", padx=(5, 20))

        Label(frame, text=texto2, bg="#d3d3d3").pack(side="left")
        entrada2 = Entry(frame, width=20)
        entrada2.pack(side="left", padx=5)

        return entrada1, entrada2

    # Salva os dados do livro no arquivo "livros.txt"
    def salvar_livro(self):
        titulo = self.campo_titulo.get().strip()
        autor = self.campo_autor.get().strip()
        ano = self.campo_ano.get().strip()
        genero = self.campo_genero.get().strip()

        # Verifica se todos os campos foram preenchidos
        if not titulo or not autor or not ano or not genero:
            messagebox.showwarning("Erro", "Preencha todos os campos.")
            return
        if not ano.isdigit():
            messagebox.showwarning("Erro", "Ano deve ser um número.")
            return

        # Confirma antes de adicionar
        confirmar = messagebox.askyesno("Confirmação", "Deseja adicionar este livro?")
        if not confirmar:
            return

        try:
            novo_id = self.gerar_novo_id()
            with open("livros.txt", "a", encoding="utf-8") as f:
                f.write(f"{novo_id};{titulo};{autor};{ano};{genero};Disponível\n")

            messagebox.showinfo("Sucesso", "Livro adicionado com sucesso!")

            # Atualiza as listas de livros se existirem
            if hasattr(self.master, "telas"):
                if "LivrosDisponiveis" in self.master.telas:
                    self.master.telas["LivrosDisponiveis"].atualizar()
                if "LivrosDisponiveisLeitor" in self.master.telas:
                    self.master.telas["LivrosDisponiveisLeitor"].atualizar()

            # Limpa os campos
            self.campo_titulo.delete(0, END)
            self.campo_autor.delete(0, END)
            self.campo_ano.delete(0, END)
            self.campo_genero.delete(0, END)

        except Exception as erro:
            messagebox.showerror("Erro", f"Erro ao salvar: {erro}")

    # Gera um novo ID baseado no arquivo livros.txt
    def gerar_novo_id(self):
        if not os.path.exists("livros.txt"):
            return 1
        with open("livros.txt", "r", encoding="utf-8") as f:
            linhas = f.readlines()
            if not linhas:
                return 1
            try:
                ids = [int(linha.split(";")[0]) for linha in linhas if linha.strip()]
                return max(ids) + 1
            except:
                return len(linhas) + 1
