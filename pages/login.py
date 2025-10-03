from tkinter import *  
from tkinter import messagebox  
from PIL import Image, ImageTk  

class PaginaLogin(Frame):  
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
        # Label grande para título da página
        titulo = Label(self, text="Bibliotecário", font=("Poppins", 18, "bold"), bg="#d3d3d3")
        titulo.pack(pady=(40, 5))  # Espaço em cima e embaixo

        # Subtítulo instruindo o usuário
        subtitulo = Label(self, text="Faça seu login:", font=("Poppins", 12), bg="#d3d3d3")
        subtitulo.pack(pady=5)

        # CAMPOS DE ENTRADA 
        # Label para campo usuário
        Label(self, text="Usuário (adm)", bg="#d3d3d3", anchor="w").pack(pady=(10, 0))
        self.entry_usuario = Entry(self, width=30)  # Caixa de texto para digitar usuário
        self.entry_usuario.pack()

        # Label para campo senha
        Label(self, text="Senha (123)", bg="#d3d3d3", anchor="w").pack(pady=(10, 0))
        self.entry_senha = Entry(self, show="*", width=30)  # Caixa de texto para senha, com caracteres ocultos
        self.entry_senha.pack()

        # BOTÕES 
        # Botão para tentar fazer login, chama o método verificar_login
        btn_entrar = Button(self, text="Entrar", bg="#837b65", fg="white",
                            width=12, height=2, command=self.verificar_login)
        btn_entrar.pack(pady=(20, 5))

        # Botão para sair da página de login e voltar para a página de entrada
        btn_voltar = Button(self, text="Sair", bg="#444", fg="white",
                            width=10, command=lambda: self.master.mostrar_tela("PaginaEntrada"))
        btn_voltar.pack()

    def verificar_login(self):
        # Verifica se o usuário e senha digitados são corretos.
        # Se sim, mostra mensagem de sucesso e muda para a tela do bibliotecário.
        # Se não, mostra mensagem de erro.

        usuario = self.entry_usuario.get()  # Pega texto digitado no campo usuário
        senha = self.entry_senha.get()      # Pega texto digitado no campo senha

        if usuario == "adm" and senha == "123":
            messagebox.showinfo("Sucesso", "Login bem-sucedido!")
            self.master.mostrar_tela("PaginaBibliotecario")  # Chama o método do master para trocar a tela
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")
