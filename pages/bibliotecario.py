from tkinter import *  
from PIL import Image, ImageTk

# Tela principal do bibliotecário após o login
class PaginaBibliotecario(Frame):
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

        # Título e instrução
        Label(self, text="Bibliotecário", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 5))
        Label(self, text="Selecione uma das opções", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # Botões principais com funções
        self.botao_entradas("Livros Disponíveis", "LivrosDisponiveis")
        self.botao_entradas("Visualizar Reservas", "VisualizarReservasBibliotecario")
        self.botao_entradas("Adicionar Livros", "PaginaAdicionarLivro")
        self.botao_entradas("Remover Livros", "RemoverLivro", cor="#8B0000")

        # Botão de sair (volta à tela inicial)
        Button(self, text="Sair", width=12, bg="#444", fg="white",
               command=lambda: master.mostrar_tela("PaginaEntrada")).pack(pady=15)

    # Cria botões de navegação de forma padronizada
    def botao_entradas(self, texto, destino, cor="#837b65"):
        Button(self, text=texto, width=25, height=2, bg=cor, fg="white",
               command=lambda: self.master.mostrar_tela(destino)).pack(pady=5)
