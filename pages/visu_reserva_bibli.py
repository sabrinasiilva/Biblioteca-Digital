from tkinter import *  
from tkinter import ttk, messagebox  
from PIL import Image, ImageTk  
import os  

class VisualizarReservasBibliotecario(Frame):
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
        btn_sair = Button(self, text="Sair", width=10, bg="#444", fg="white",
                          command=lambda: master.mostrar_tela("PaginaBibliotecario"))
        btn_sair.place(relx=1.0, x=-20, y=20, anchor="ne")

        # TÍTULOS
        Label(self, text="Reservas Ativas", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 5))
        Label(self, text="Selecione uma reserva para remover", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # TABELA 
        colunas = ("ID Livro", "Título", "Autor", "Leitor", "Data Empréstimo", "Data Devolução")
        self.tree = ttk.Treeview(self, columns=colunas, show="headings")
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(pady=10)

        # BOTÕES 
        frame_botoes = Frame(self, bg="#d3d3d3")
        frame_botoes.pack(pady=10)

        btn_remover = Button(frame_botoes, text="Remover", bg="darkred", fg="white", width=15,
                             command=self.remover_reserva)
        btn_remover.pack()

        self.carregar_reservas()

    def atualizar(self):
        self.carregar_reservas()

    def carregar_reservas(self):
        self.tree.delete(*self.tree.get_children())
        if os.path.exists("emprestimos.txt"):
            with open("emprestimos.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    if len(partes) == 6:
                        self.tree.insert("", END, values=partes)

    def remover_reserva(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Aviso", "Selecione uma reserva para remover.")
            return

        dados = self.tree.item(item, "values")

        confirmar = messagebox.askyesno("Confirmação",
                                        f"Deseja remover a reserva do livro '{dados[1]}' para {dados[3]}?")
        if not confirmar:
            return

        nova_lista = []
        with open("emprestimos.txt", "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) == 6:
                    if not (partes[0] == dados[0] and partes[3] == dados[3]):
                        nova_lista.append(linha)

        with open("emprestimos.txt", "w", encoding="utf-8") as f:
            f.writelines(nova_lista)

        messagebox.showinfo("Sucesso", "Reserva removida com sucesso!")
        self.carregar_reservas()
        self.tree.delete(item)
