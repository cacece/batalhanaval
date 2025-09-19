class Embarcacao:
    def __init__(self, nome, tamanho):
        self.nome = nome
        self.tamanho = tamanho
        self.posicao = []
        self.acertos = 0

    def definir_posicao(self, posicoes):
        self.posicao = posicoes

    def registrar_ataque(self, coordenada_ataque):
        if coordenada_ataque in self.posicao:
            if self.acertos < self.tamanho:
                 self.acertos += 1
            return True
        return False

    def foi_afundado(self):
        return self.acertos == self.tamanho