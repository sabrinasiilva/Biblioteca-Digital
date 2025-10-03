from tkinter import *  
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import datetime

# CLASSE QUE REPRESENTA UM ALUGUEL 
class Aluguel:
    def __init__(self, id_livro, titulo, autor, nome_leitor, data_reserva, data_devolucao):
        self.id_livro = id_livro
        self.titulo = titulo
        self.autor = autor
        self.nome_leitor = nome_leitor
        self.data_reserva = data_reserva
        self.data_devolucao = data_devolucao

    def to_line(self):
        return f"{self.id_livro};{self.titulo};{self.autor};{self.nome_leitor};{self.data_reserva};{self.data_devolucao}\n"

# TELA 
class LivrosDisponiveisLeitor(Frame):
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

        # BOTÃO SAIR 
        Button(self, text="Sair", width=10, bg="#444", fg="white",
               command=lambda: master.mostrar_tela("PaginaLeitor")).place(relx=1.0, x=-20, y=20, anchor="ne")

        # TÍTULO DA TELA 
        Label(self, text="Livros Disponíveis", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 10))

        # TABELA DE LIVROS 
        colunas = ("ID", "Título", "Autor", "Ano", "Gênero", "Status")
        self.tree = ttk.Treeview(self, columns=colunas, show="headings")
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(pady=10)

        # CAMPO DE NOME DO LEITOR 
        frame_campos = Frame(self, bg="#d3d3d3")
        frame_campos.pack(pady=10)

        Label(frame_campos, text="Seu nome:", bg="#d3d3d3").grid(row=0, column=0, sticky="w", padx=5)
        self.entry_nome = Entry(frame_campos)
        self.entry_nome.grid(row=1, column=0, padx=5, pady=(0, 10))

        # BOTÕES DE AÇÃO 
        frame_botoes = Frame(self, bg="#d3d3d3")
        frame_botoes.pack(pady=5)

        Button(frame_botoes, text="Reservar Livro", bg="#837b65", fg="white", command=self.reservar_livro).pack(side="left", padx=10)
        Button(frame_botoes, text="Ver Reservas", bg="#277", fg="white",
               command=lambda: master.mostrar_tela("VisualizarReservas")).pack(side="left", padx=10)

        # Atualiza a tabela ao abrir a tela
        self.atualizar()

    # ATUALIZA A TABELA COM OS LIVROS DISPONÍVEIS 
    def atualizar(self):
        self.tree.delete(*self.tree.get_children())

        if os.path.exists("livros.txt"):
            with open("livros.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    if len(partes) == 6 and partes[5].lower() == "disponível":
                        self.tree.insert("", END, values=partes)

    # FUNÇÃO DE RESERVA DE LIVRO
    def reservar_livro(self):
        livro_selecionado = self.tree.focus()

        if not livro_selecionado:
            messagebox.showwarning("Aviso", "Selecione um livro para reservar.")
            return

        dados_livro = self.tree.item(livro_selecionado, "values")
        id_livro = int(dados_livro[0])
        titulo = dados_livro[1]
        autor = dados_livro[2]
        nome_leitor = self.entry_nome.get().strip()

        if not nome_leitor:
            messagebox.showwarning("Aviso", "Digite seu nome.")
            return

        hoje = datetime.date.today()
        data_reserva = hoje.strftime("%Y-%m-%d")
        data_devolucao = (hoje + datetime.timedelta(days=45)).strftime("%Y-%m-%d")

        alugueis = []
        if os.path.exists("emprestimos.txt"):
            with open("emprestimos.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    if len(partes) == 6:
                        alugueis.append(Aluguel(int(partes[0]), partes[1], partes[2], partes[3], partes[4], partes[5]))

        for aluguel in alugueis:
            if aluguel.id_livro == id_livro:
                messagebox.showinfo("Informação", "Este livro já está reservado.")
                return

        novo_aluguel = Aluguel(id_livro, titulo, autor, nome_leitor, data_reserva, data_devolucao)
        alugueis.append(novo_aluguel)

        with open("emprestimos.txt", "w", encoding="utf-8") as f:
            for aluguel in alugueis:
                f.write(aluguel.to_line())

        # Atualiza o status do livro no arquivo
        linhas = []
        with open("livros.txt", "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) == 6 and int(partes[0]) == id_livro:
                    partes[5] = "Indisponível"
                linhas.append(";".join(partes))

        with open("livros.txt", "w", encoding="utf-8") as f:
            for linha in linhas:
                f.write(linha + "\n")

        messagebox.showinfo("Sucesso", "Livro reservado com sucesso!")
        self.atualizar()
        self.entry_nome.delete(0, END)
        self.entry_nome.focus()