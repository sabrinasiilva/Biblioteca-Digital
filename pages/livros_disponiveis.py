from tkinter import * 
from tkinter import ttk  
import os  
from tkinter import messagebox  
from PIL import Image, ImageTk  

class LivrosDisponiveis(Frame):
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

        # TÍTULO 
        # Cria um Label com o título da página
        Label(self, text="Livros Disponíveis", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 10))

        # ESTILO DA TABELA 
        style = ttk.Style()
        style.configure("Treeview",
                        background="#f0f0f0",  # Cor de fundo das linhas
                        foreground="black",    # Cor do texto
                        rowheight=30,          # Altura das linhas
                        fieldbackground="#f0f0f0")  # Fundo dos campos
        style.map("Treeview", background=[("selected", "#6a8caf")])  # Cor da linha selecionada

        # TABELA DE LIVROS 
        colunas = ("ID", "Titulo", "Autor", "Ano", "Gênero", "Status")  # Cabeçalhos das colunas
        self.tree = ttk.Treeview(self, columns=colunas, show="headings", height=8)  # Cria a tabela sem a coluna padrão

        # Define o título e o alinhamento das colunas
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110, anchor="center")

        self.tree.pack(pady=10)  # Exibe a tabela

        # Quando uma linha for selecionada, chama o método preencher_campos
        self.tree.bind("<<TreeviewSelect>>", self.preencher_campos)

        # CAMPOS DE EDIÇÃO 
        self.campos = {}  # Dicionário para armazenar os campos de entrada

        form_frame = Frame(self, bg="#d3d3d3")  # Frame para organizar os campos
        form_frame.pack(pady=10)

        for i, campo in enumerate(colunas):
            Label(form_frame, text=campo, bg="#d3d3d3").grid(row=0, column=i)  # Cria o label do campo
            entry = Entry(form_frame, width=15)  # Campo de entrada
            entry.grid(row=1, column=i, padx=5)
            self.campos[campo] = entry  # Armazena para usar depois

        # BOTÕES 
        Button(self, text="Salvar Alterações", bg="#837b65", fg="white",
               command=self.atualizar_linha).pack(pady=5)

        Button(self, text="Sair", width=10, bg="#444", fg="white",
               command=lambda: master.mostrar_tela("PaginaBibliotecario")).pack(pady=(0, 10))

        self.item_selecionado = None  # Linha atualmente selecionada
        self.atualizar()  # Carrega os dados da tabela

    def atualizar(self):
        # Remove todos os itens da tabela
        self.tree.delete(*self.tree.get_children())

        # Carrega os dados do arquivo livros.txt
        if os.path.exists("livros.txt"):
            with open("livros.txt", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")
                    if len(partes) == 6:
                        self.tree.insert("", END, values=partes)

    def preencher_campos(self, event):
        # Preenche os campos de edição com os dados da linha selecionada
        selecionado = self.tree.selection()
        if selecionado:
            self.item_selecionado = selecionado[0]
            valores = self.tree.item(self.item_selecionado)["values"]
            colunas = list(self.campos.keys())

            for i in range(len(colunas)):
                self.campos[colunas[i]].delete(0, END)
                self.campos[colunas[i]].insert(0, valores[i])

    def atualizar_linha(self):
        # Atualiza os dados da linha selecionada com os novos valores dos campos
        if not self.item_selecionado:
            messagebox.showwarning("Aviso", "Selecione uma linha da tabela para editar.")
            return

        novos_valores = [self.campos[campo].get() for campo in self.campos]
        self.tree.item(self.item_selecionado, values=novos_valores)
        self.salvar_alteracoes()

        for entry in self.campos.values():
            entry.delete(0, END)

        self.tree.selection_remove(self.item_selecionado)
        self.item_selecionado = None

        messagebox.showinfo("Sucesso", "Livro atualizado com sucesso!")

    def salvar_alteracoes(self):
        # Salva todos os dados da tabela no arquivo livros.txt
        with open("livros.txt", "w", encoding="utf-8") as f:
            for item in self.tree.get_children():
                valores = self.tree.item(item)["values"]
                linha = ";".join(str(v) for v in valores)
                f.write(linha + "\n")

        messagebox.showinfo("Sucesso", "Alterações salvas com sucesso!")
