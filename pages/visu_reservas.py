from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

# Classe principal 
class VisualizarReservas(Frame):
    def __init__(self, master):
        super().__init__(master, bg="#d3d3d3")
        self.master = master
        self.pack(fill="both", expand=True)

        # Logo
        try:
            img = Image.open("logo.png")
            img = img.resize((80, 80))
            self.logo_img = ImageTk.PhotoImage(img)
            Label(self, image=self.logo_img, bg="#d3d3d3").place(x=30, y=20)
        except:
            Label(self, text="[Logo]", font=("Arial", 20, "bold"), bg="#d3d3d3").place(x=30, y=20)

        # Título
        Label(self, text="Reservas Feitas", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 5))

        # Subtítulo
        Label(self, text="Selecione para devolver o livro", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # Criação da Tabela que exibe as reservas feitas
        colunas = ("ID", "Título", "Autor", "Leitor", "Data de Empréstimo", "Data para Devolução")
        self.tree = ttk.Treeview(self, columns=colunas, show="headings", height=10)

        # Define o título e o tamanho de cada coluna
        for col in colunas:
            self.tree.heading(col, text=col)                # Define o título da coluna
            self.tree.column(col, width=120, anchor="center")  # Largura e alinhamento
        self.tree.pack(pady=10, padx=10, fill='x')          # Posiciona a tabela na tela

        # Campo onde o usuário digita seu nome para devolver livro
        Label(self, text="Seu nome:", bg="#d3d3d3").pack()
        self.entry_nome = Entry(self)
        self.entry_nome.pack(pady=(0, 10))

        # Botão para confirmar devolução do livro 
        Button(self, text="Devolver Livro", bg="#444", fg="white", width=15,
               command=self.devolver_livro).pack(pady=(10, 5))

        # Botão para voltar à tela anterior (tela do leitor) 
        Button(self, text="Voltar", bg="#837b65", fg="white", width=10,
               command=lambda: self.master.mostrar_tela("PaginaLeitor")).pack()

        # Carrega as reservas já existentes no arquivo ao abrir a tela 
        self.carregar_reservas()

    def atualizar(self):
        # Atualiza a tabela recarregando os dados do arquivo
        self.carregar_reservas()

    def carregar_reservas(self):
        # Remove todos os dados antigos da tabela
        self.tree.delete(*self.tree.get_children())

        # Verifica se o arquivo de reservas existe
        if os.path.exists("emprestimos.txt"):
            with open("emprestimos.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    # Só adiciona linhas com 6 campos (dados válidos)
                    if len(partes) == 6:
                        self.tree.insert("", END, values=partes)
        else:
            print("Arquivo emprestimos.txt não encontrado.")

    def devolver_livro(self):
        # Pega o item atualmente selecionado na tabela
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Aviso", "Selecione um livro para devolver.")
            return

        # Captura e limpa o nome digitado pelo usuário
        nome_digitado = self.entry_nome.get().strip()
        if not nome_digitado:
            messagebox.showwarning("Aviso", "Digite seu nome para devolver o livro.")
            return

        # Obtém os dados da linha selecionada da tabela
        dados = self.tree.item(item, "values")
        nome_reserva = dados[3].strip()  # Nome da pessoa que fez a reserva

        # Verifica se o nome digitado é igual ao nome da reserva (sem diferenciar maiúsculas/minúsculas)
        if nome_digitado.lower() != nome_reserva.lower():
            messagebox.showerror("Erro", "Este livro foi reservado por outro usuário.")
            return

        # Pergunta ao usuário se ele realmente quer devolver
        confirmar = messagebox.askyesno("Confirmação", f"Deseja devolver o livro: {dados[1]}?")
        if not confirmar:
            return

        id_livro = dados[0]  # Pega o ID do livro da reserva

        # Remove a linha do arquivo de reservas 
        novas_linhas = []
        with open("emprestimos.txt", "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) == 6:
                    # Só mantém a linha se for diferente da reserva que está sendo devolvida
                    if not (partes[0] == id_livro and partes[3].strip().lower() == nome_digitado.lower()):
                        novas_linhas.append(linha)

        # Regrava o arquivo com as linhas restantes (sem a devolvida)
        with open("emprestimos.txt", "w", encoding="utf-8") as f:
            f.writelines(novas_linhas)

        # Atualiza o status do livro para "Disponível" no arquivo livros.txt 
        if os.path.exists("livros.txt"):
            novo_conteudo = []
            with open("livros.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    if len(partes) == 6 and partes[0] == id_livro:
                        partes[5] = "Disponível"  # Atualiza o campo de status
                    novo_conteudo.append(";".join(partes))

            # Salva as alterações no arquivo
            with open("livros.txt", "w", encoding="utf-8") as f:
                for linha in novo_conteudo:
                    f.write(linha + "\n")
        else:
            messagebox.showerror("Erro", "O arquivo livros.txt não foi encontrado.")
            return

        # Mostra mensagem de sucesso, limpa o campo de nome e atualiza a tabela
        messagebox.showinfo("Sucesso", "Livro devolvido com sucesso!")
        self.entry_nome.delete(0, END)
        self.carregar_reservas()
