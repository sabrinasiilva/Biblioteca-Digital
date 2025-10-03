from tkinter import *  
from tkinter import ttk, messagebox  
import os  
from PIL import Image, ImageTk

class RemoverLivro(Frame):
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

        # TÍTULOS
        Label(self, text="Remover Livros", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 5))
        Label(self, text="Selecione o livro que deseja remover", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # TABELA 
        colunas = ("ID", "Titulo", "Autor", "Ano", "Gênero", "Status")
        self.tree = ttk.Treeview(self, columns=colunas, show="headings")
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(pady=10)

        # BOTÕES
        Button(self, text="Remover", bg="#8B0000", fg="white", width=15, command=self.remover).pack(pady=(10, 5))
        Button(self, text="Sair", bg="#444", fg="white", width=10,
               command=lambda: master.mostrar_tela("PaginaBibliotecario")).pack()

        self.atualizar()  # Carrega os livros na tabela ao iniciar

    def atualizar(self):
        # Limpa a tabela e recarrega os livros do arquivo
        self.tree.delete(*self.tree.get_children())
        if os.path.exists("livros.txt"):
            with open("livros.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    self.tree.insert("", END, values=partes)

    def remover(self):
        # Remove o livro selecionado e atualiza o arquivo e a tabela
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Atenção", "Selecione um livro para remover.")
            return

        valores = self.tree.item(item, "values")
        confirmar = messagebox.askyesno("Confirmação", f"Deseja remover o livro: {valores[1]}?")
        if not confirmar:
            return

        novas_linhas = []
        with open("livros.txt", "r", encoding="utf-8") as f:
            for linha in f:
                if not linha.startswith(valores[0] + ";"):
                    novas_linhas.append(linha)

        with open("livros.txt", "w", encoding="utf-8") as f:
            f.writelines(novas_linhas)

        messagebox.showinfo("Sucesso", "Livro removido com sucesso!")
        self.atualizar()
        self.tree.selection_clear()
