import numpy as np

def salvar_jogo(nome_arquivo, tabuleiro, navios_info):
    with open(nome_arquivo, "w") as arquivo:
        linhas, colunas = tabuleiro.shape
        arquivo.write(f"{linhas} {colunas}\n")

        for linha in tabuleiro:
            arquivo.write("".join(linha) + "\n")
        
        arquivo.write(f"{len(navios_info)}\n")
        
        for navio_info in navios_info:
            arquivo.write(f"{navio_info['nome']},{navio_info['tamanho']},{navio_info['acertos']}\n")
            posicoes_str = ";".join([f"{p[0]},{p[1]}" for p in navio_info["posicoes"]])
            arquivo.write(f"{posicoes_str}\n")

        """
        Guarda as informações do jogo anterior
        Como linhas e colunas atacadas
        E embarcações afundadas ou não

        """


def carregar_jogo(nome_arquivo):
    with open(nome_arquivo, "r") as arquivo:
        linhas_arquivo = arquivo.readlines()

    quantidade_linhas, quantidade_colunas = map(int, linhas_arquivo[0].split())
    matriz = [list(linha.strip()) for linha in linhas_arquivo[1:1+quantidade_linhas]]
    tabuleiro = np.array(matriz, dtype=str)

    cursor = 1 + quantidade_linhas
    num_navios = int(linhas_arquivo[cursor].strip())
    cursor += 1
    
    navios_info = []
    for _ in range(num_navios):
        nome, tamanho, acertos = linhas_arquivo[cursor].strip().split(",")
        cursor += 1
        posicoes_str = linhas_arquivo[cursor].strip().split(";")
        cursor += 1
        
        posicoes = []
        if posicoes_str[0]:
            for p_str in posicoes_str:
                l, c = map(int, p_str.split(","))
                posicoes.append([l, c])

        navios_info.append({
            "nome": nome,
            "tamanho": int(tamanho),
            "acertos": int(acertos),
            "posicoes": posicoes
        })

    return tabuleiro, navios_info