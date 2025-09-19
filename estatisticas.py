import numpy as np

def contar_total(tabuleiro):
    return tabuleiro.size

def contar_acertos(tabuleiro):
    return int(np.count_nonzero(tabuleiro == "O"))

def contar_erros(tabuleiro):
    return int(np.count_nonzero(tabuleiro == "X"))

def contar_nao_atacadas(tabuleiro):
    return int(np.count_nonzero(tabuleiro == "~"))

def calcular_porcentagem_acertos(acertos, erros):
    total_jogadas = acertos + erros
    if total_jogadas == 0:
        return 0.0
    return (acertos / total_jogadas) * 100

def estatisticas_tabuleiro(tabuleiro):
    acertos = contar_acertos(tabuleiro)
    erros = contar_erros(tabuleiro)
    
    estatisticas = {
        "total_posicoes": contar_total(tabuleiro),
        "acertos": acertos,
        "erros": erros,
        "nao_atacadas": contar_nao_atacadas(tabuleiro),
        "porcentagem_acertos": calcular_porcentagem_acertos(acertos, erros)
    }
    return estatisticas

def ordenar_posicoes_atacadas(tabuleiro):
    posicoes_O = np.argwhere(tabuleiro == "O")
    posicoes_X = np.argwhere(tabuleiro == "X")
    posicoes_atacadas = np.vstack([posicoes_O, posicoes_X])
    
    indices_ordenados = np.lexsort((posicoes_atacadas[:, 1], posicoes_atacadas[:, 0]))
    
    return posicoes_atacadas[indices_ordenados]