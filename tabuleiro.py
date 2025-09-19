import string
import numpy as np

def imprimir_tabuleiro(tabuleiro_feito):
    colunas = tabuleiro_feito.shape[1]
    letras = list(string.ascii_uppercase)[:colunas]
    print("   " + " ".join(letras))
    for i, linha_atual in enumerate(tabuleiro_feito, start=1):
        print(f"{i:2} " + " ".join(linha_atual))

def criar_tabuleiro():
    while True:
        linhas_texto = input("Digite o numero de linhas do tabuleiro: ")
        if linhas_texto.isdigit():
            linhas = int(linhas_texto)
            if linhas > 0:
                break
            else:
                print("O numero precisa ser maior que zero.")
        else:
            print("Entrada inválida. Por favor, digite um número.")

    while True:
        colunas_texto = input("Digite o numero de colunas do tabuleiro: ")
        if colunas_texto.isdigit():
            colunas = int(colunas_texto)
            if colunas > 0:
                break
            else:
                print("O número precisa ser maior que zero.")
        else:
            print("Entrada inválida. Por favor, digite um número.")

    tabuleiro = np.full((linhas, colunas), "~", dtype=str)
    return tabuleiro, linhas, colunas