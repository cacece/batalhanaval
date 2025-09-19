import numpy as np
import random
from embarcacao import Embarcacao

class JogoLogica:
    BARCOS_CONFIG = {
        "Porta-aviões": 5,
        "Navio-tanque": 4,
        "Contratorpedeiro": 3,
        "Submarino": 2,
    }

    def __init__(self, linhas, colunas):
        self.linhas = linhas
        self.colunas = colunas
        self.tabuleiro = np.full((linhas, colunas), "~", dtype=str)
        self.embarcacoes = []
        self.posicoes_ocupadas = set()

    def novo_jogo(self):
        self.tabuleiro = np.full((self.linhas, self.colunas), "~", dtype=str)
        self.embarcacoes = []
        self.posicoes_ocupadas = set()
        self._posicionar_embarcacoes_aleatorias()

        """
        Reseta as informações anteriores e começa um novo jogo
        """

    def _posicionar_embarcacoes_aleatorias(self):
        max_barcos = (self.linhas * self.colunas) // 20
        num_barcos = random.randint(2, max(2, max_barcos))
        
        for i in range(num_barcos):
            nome_barco, tamanho = random.choice(list(self.BARCOS_CONFIG.items()))
            nome_barco = f"{nome_barco} {i+1}"
            barco = Embarcacao(nome_barco, tamanho)
            
            self._posicionar_embarcacao(barco)
            self.embarcacoes.append(barco)

    def _posicionar_embarcacao(self, barco):
        posicionado = False
        while not posicionado:
            orientacao = random.choice(["horizontal", "vertical"])
            if orientacao == "horizontal":
                linha = random.randint(0, self.linhas - 1)
                coluna = random.randint(0, self.colunas - barco.tamanho)
                posicoes = [(linha, coluna + i) for i in range(barco.tamanho)]
            else:
                linha = random.randint(0, self.linhas - barco.tamanho)
                coluna = random.randint(0, self.colunas - 1)
                posicoes = [(linha + i, coluna) for i in range(barco.tamanho)]
            
            if not any(p in self.posicoes_ocupadas for p in posicoes):
                barco.definir_posicao([list(p) for p in posicoes])
                for p in posicoes:
                    self.posicoes_ocupadas.add(p)
                posicionado = True
        """
        Posiciona, aleatoriamente, as embarcações no tabuleiro

        """

    def atacar(self, linha, coluna):
        if self.tabuleiro[linha, coluna] in ["O", "X"]:
            return "repetido", None

        coordenada = [linha, coluna]
        acertou_algo = False
        for barco in self.embarcacoes:
            if barco.registrar_ataque(coordenada):
                self.tabuleiro[linha, coluna] = "O"
                acertou_algo = True
                if barco.foi_afundado():
                    return "afundou", barco.nome
                return "acerto", None
        
        if not acertou_algo:
            self.tabuleiro[linha, coluna] = "X"
            return "erro", None
        """
        Verifica se afundou ou não uma embarcação
        """

    def verificar_fim_de_jogo(self):
        return all(barco.foi_afundado() for barco in self.embarcacoes)
    """
    Fim de jogo após afundar todas as embarcações

    """

    def carregar_estado(self, tabuleiro, navios_info):
        """
        Carrega o jogo anteriormente salvo pelo usuario

        """
        self.tabuleiro = tabuleiro
        self.embarcacoes = []
        self.posicoes_ocupadas = set()
        for info in navios_info:
            barco = Embarcacao(info["nome"], info["tamanho"])
            barco.definir_posicao(info["posicoes"])
            barco.acertos = info["acertos"]
            self.embarcacoes.append(barco)
            for pos in info["posicoes"]:
                self.posicoes_ocupadas.add(tuple(pos))