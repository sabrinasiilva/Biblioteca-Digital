# BIBLIOTECA
from tkinter import *  # Importa todos os elementos do tkinter

# IMPORTAÇÃO DAS TELAS
from pages.entrada import PaginaEntrada
from pages.login import PaginaLogin
from pages.bibliotecario import PaginaBibliotecario
from pages.adicionar_livro import PaginaAdicionarLivro
from pages.remover_livro import RemoverLivro
from pages.livros_disponiveis import LivrosDisponiveis
from pages.livros_disponiveis_leitor import LivrosDisponiveisLeitor
from pages.leitor import PaginaLeitor
from pages.visu_reservas import VisualizarReservas
from pages.visu_reserva_bibli import VisualizarReservasBibliotecario

# JANELA PRINCIPAL DO SISTEMA 
class JanelaPrincipal(Tk):
    def __init__(self):
        super().__init__()
        self.iniciar_janela()  # Chama a função que configura a janela

    # Função que configura a janela principal
    def iniciar_janela(self):
        self.title("Sistema Biblioteca Digital")   # Define o título da janela
        self.configure(bg="#d3d3d3")               # Define a cor de fundo
        self.resizable(True, True)                 # Permite redimensionar

        # Área onde todas as telas vão aparecer
        area_telas = Frame(self)
        area_telas.pack(fill="both", expand=True)

        # Cria um dicionário que vai guardar todas as telas
        self.telas = {}

        # Lista com todas as classes de tela que serão usadas
        for TelaClasse in (
            PaginaEntrada, PaginaLogin, PaginaBibliotecario,
            PaginaAdicionarLivro, RemoverLivro, LivrosDisponiveis,
            PaginaLeitor, VisualizarReservas,
            LivrosDisponiveisLeitor, VisualizarReservasBibliotecario
        ):
            nome_tela = TelaClasse.__name__       # Nome da tela (ex: "PaginaLogin")
            tela = TelaClasse(self)               # Cria a tela passando self (janela principal)
            self.telas[nome_tela] = tela          # Guarda no dicionário
            tela.grid(row=0, column=0, sticky="nsew", in_=area_telas)  # Posiciona na grade

        # Mostra a primeira tela (página de entrada)
        self.mostrar_tela("PaginaEntrada")

    # Função que exibe qualquer tela pela string do nome
    def mostrar_tela(self, nome_tela):
        tela = self.telas[nome_tela]  # Pega a tela que queremos exibir
        tela.tkraise()                # Coloca essa tela "por cima" das outras

        # Se a tela tiver uma função chamada "atualizar", ela será chamada
        if hasattr(tela, "atualizar"):
            tela.atualizar()


# PONTO DE PARTIDA DO PROGRAMA
if __name__ == "__main__":
    sistema = JanelaPrincipal()  # Cria a janela principal
    sistema.mainloop()           # Inicia o loop do tkinter (mantém a janela aberta)
