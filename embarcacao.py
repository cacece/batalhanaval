class Embarcacao:
    def __init__(self, nome, tamanho):
        self.nome = nome
        self.tamanho = tamanho
        self.posicao = []
        self.acertos = 0

        """
        Define a classe embarcação
        """

    def definir_posicao(self, posicoes):
        self.posicao = posicoes

    def registrar_ataque(self, coordenada_ataque):
        if coordenada_ataque in self.posicao:
            if self.acertos < self.tamanho:
                 self.acertos += 1
            return True
        return False
    """
    Define se a embarcação foi atacada ou não
    """


    def foi_afundado(self):
        return self.acertos == self.tamanho