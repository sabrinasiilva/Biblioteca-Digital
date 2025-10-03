from tkinter import *  
from PIL import Image, ImageTk
from tkinter import messagebox

# Tela inicial do sistema — escolha entre Leitor e Bibliotecário
class PaginaEntrada(Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.configure(bg="#d3d3d3")  

        # Logo
        try:
            img = Image.open("logo.png")
            img = img.resize((80, 80))
            self.logo_img = ImageTk.PhotoImage(img)
            Label(self, image=self.logo_img, bg="#d3d3d3").place(x=10, y=10)
        except:
            Label(self, text="[Logo]", font=("Arial", 20, "bold"), bg="#d3d3d3").place(x=10, y=10)

        Label(self, text="Bem-vindo ao sistema de Biblioteca Digital",
              font=("Arial", 14, "bold"), bg="#d3d3d3").pack(pady=(100, 5))  

        Label(self, text="Escolha seu perfil de acesso:",
              font=("Arial", 12), bg="#d3d3d3").pack(pady=10)

        # Botões: Leitor e Bibliotecário
        frame_botoes = Frame(self, bg="#d3d3d3")
        frame_botoes.pack(pady=10)

        Button(frame_botoes, text="Leitor", font=("Arial", 12),
               bg="#837b65", fg="white", width=12, height=2,
               command=self.entrar_como_leitor).pack(side="left", padx=20)

        Button(frame_botoes, text="Bibliotecário", font=("Arial", 12),
               bg="#837b65", fg="white", width=12, height=2,
               command=self.entrar_como_bibliotecario).pack(side="left", padx=20)

        # Botão "Sair"
        Button(self, text="Sair", width=12, bg="#444", fg="white",
               command=master.quit).pack(pady=20)

    # Troca para tela de leitor 
    def entrar_como_leitor(self):
        self.master.mostrar_tela("PaginaLeitor")

    # Troca para tela de login 
    def entrar_como_bibliotecario(self):
        self.master.mostrar_tela("PaginaLogin")
