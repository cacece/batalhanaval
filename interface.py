import tkinter as tk
from tkinter import messagebox, simpledialog
import string
from jogo_logica import JogoLogica
from salvar import salvar_jogo, carregar_jogo

class TkinterGameUI:
    def __init__(self, master, linhas=10, colunas=10):
        self.master = master
        self.linhas = linhas
        self.colunas = colunas
        self.jogo = JogoLogica(linhas, colunas)
        """
        Cria o tabuleiro inicial para começar o jogo
        """
        self.buttons = []
        self.setup_ui()
        self.novo_jogo()

        """
        Mostra o HUD inicial do jogo, com novo jogo e carregar jogo
        """

    def setup_ui(self):
        self.master.title("Batalha Naval")

        board_frame = tk.Frame(self.master, padx=10, pady=10)
        board_frame.grid(row=0, column=0)

        letras = list(string.ascii_uppercase)[:self.colunas]
        for c, letra in enumerate(letras):
            tk.Label(board_frame, text=letra, font=("Arial", 12, "bold")).grid(row=0, column=c+1)
        for r in range(self.linhas):
            tk.Label(board_frame, text=str(r+1), font=("Arial", 12, "bold")).grid(row=r+1, column=0)
        """
        Mostra a posição em letras e números das linhas e colunas do tabuleiro
        """

        self.buttons = []
        for r in range(self.linhas):
            row_buttons = []
            for c in range(self.colunas):
                button = tk.Button(board_frame, text="~", width=4, height=2,
                                   command=lambda r=r, c=c: self.handle_click(r, c))
                button.grid(row=r+1, column=c+1)
                row_buttons.append(button)
            self.buttons.append(row_buttons)

            """
            Mostra as linhas não marcadas ainda pelo usuario em forma de ~

            """

        control_frame = tk.Frame(self.master, padx=10, pady=10)
        control_frame.grid(row=1, column=0)
        
        self.message_label = tk.Label(control_frame, text="Bem-vindo à Batalha Naval!", font=("Arial", 14))
        self.message_label.pack(pady=(0, 10))

        btn_novo = tk.Button(control_frame, text="Novo Jogo", command=self.novo_jogo)
        btn_novo.pack(side=tk.LEFT, padx=5)

        btn_carregar = tk.Button(control_frame, text="Carregar Jogo", command=self.carregar_jogo_ui)
        btn_carregar.pack(side=tk.LEFT, padx=5)

        btn_sair = tk.Button(control_frame, text="Sair", command=self.sair_jogo)
        btn_sair.pack(side=tk.LEFT, padx=5)

        """
        Melhora o design do HUD para ficar mais organizado
        """

    def handle_click(self, linha, coluna):
        resultado, info = self.jogo.atacar(linha, coluna)
        """
        Comando para ler o ataque do usuario atraves do click do mouse
        """
        
        if resultado == "repetido":
            self.message_label.config(text="Posição já atacada. Tente outra.")
            return

        button = self.buttons[linha][coluna]
        if resultado in ["acerto", "afundou"]:
            button.config(text="O", bg="red", state="disabled")
            self.message_label.config(text="Acertou!")
        else:
            button.config(text="X", bg="lightblue", state="disabled")
            self.message_label.config(text="Errou!")

        if resultado == "afundou":
            self.message_label.config(text=f"Você afundou o {info}!")

            """
            Verifica a situação atual do jogo, se acertou ou afundou a embarcação
            """
        
        if self.jogo.verificar_fim_de_jogo():
            messagebox.showinfo("Fim de Jogo", "Parabéns! Você afundou todas as embarcações!")
            self.novo_jogo()
        else:
            self.salvar_jogo_auto()

    def novo_jogo(self):
        self.jogo.novo_jogo()
        self.atualizar_tabuleiro_ui()
        self.message_label.config(text="Novo jogo iniciado. Boa sorte!")

    def carregar_jogo_ui(self):
        try:
            tabuleiro, navios_info = carregar_jogo("save.txt")
            self.jogo.carregar_estado(tabuleiro, navios_info)
            self.atualizar_tabuleiro_ui()
            self.message_label.config(text="Jogo carregado com sucesso!")
        except FileNotFoundError:
            messagebox.showerror("Erro", "Nenhum jogo salvo encontrado (save.txt).")
        """
        Verifica se o arquivo existe para carregar o jogo
        """
    def salvar_jogo_auto(self):
        navios_info = [{
            "nome": n.nome, "tamanho": n.tamanho, 
            "acertos": n.acertos, "posicoes": n.posicao
        } for n in self.jogo.embarcacoes]
        salvar_jogo("save.txt", self.jogo.tabuleiro, navios_info)
        """
        Salva o jogo.
        """

    def sair_jogo(self):
        if messagebox.askyesno("Sair", "Deseja salvar o jogo antes de sair?"):
            self.salvar_jogo_auto()
        self.master.destroy()

    def atualizar_tabuleiro_ui(self):
        for r in range(self.linhas):
            for c in range(self.colunas):
                button = self.buttons[r][c]
                simbolo = self.jogo.tabuleiro[r, c]
                button.config(text=simbolo, state="normal", bg="SystemButtonFace")
                if simbolo == "O":
                    button.config(bg="red", state="disabled")
                elif simbolo == "X":
                    button.config(bg="lightblue", state="disabled")
    
def iniciar_jogo_grafico():
    root = tk.Tk()
    
    linhas, colunas = 10, 10
    
    game_ui = TkinterGameUI(root, linhas, colunas)
    root.mainloop()
    """
    Guarda tudo para iniciar o jogo na main.

    """