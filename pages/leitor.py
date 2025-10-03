from tkinter import *  
from PIL import Image, ImageTk

# Tela que aparece para o Leitor após escolher o perfil na página inicial
class PaginaLeitor(Frame):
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
        Label(self, text="Leitor", font=("Arial", 18, "bold"), bg="#d3d3d3").pack(pady=(50, 5))
        Label(self, text="Selecione uma das opções", font=("Arial", 12), bg="#d3d3d3").pack(pady=5)

        # BOTÕES DE MENU 
        self.entradas("Livros Disponíveis", "LivrosDisponiveisLeitor")
        self.entradas("Visualizar Reservas", "VisualizarReservas")

        # BOTÃO SAIR 
        Button(self, text="Sair", width=12, bg="#444", fg="white",
               command=lambda: master.mostrar_tela("PaginaEntrada")).pack(pady=15)

    # Cria botões padronizados para as opções do menu
    def entradas(self, texto, destino, cor="#837b65"):
        Button(self, text=texto, width=25, height=2, bg=cor, fg="white",
               command=lambda: self.master.mostrar_tela(destino)).pack(pady=5)
