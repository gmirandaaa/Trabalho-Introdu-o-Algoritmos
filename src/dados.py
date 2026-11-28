import os


def salvar_recorde(caminho_arquivo, pontuacao):
    """
    Salva a maior pontuação em um arquivo.
    """
    pasta = os.path.dirname(caminho_arquivo)

    if pasta:
        os.makedirs(pasta, exist_ok=True)

    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """
    Carrega o recorde salvo.

    Se o arquivo não existir ou não possuir
    um número válido, retorna zero.
    """
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)
    except (FileNotFoundError, ValueError):
        return 0


def carregar_ranking(caminho_arquivo, limite=5):
    """
    Carrega as pontuações salvas em ordem decrescente.
    Retorna uma lista de dicionários: [{"pontos": int, "estado": str}, ...].
    """
    entradas = []

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha or ";" not in linha:
                    continue

                partes = linha.split(";", 1)
                pontos = int(partes[0].strip())
                estado = partes[1].strip() or "encerrada"
                entradas.append({"pontos": pontos, "estado": estado})
    except (FileNotFoundError, ValueError):
        return []

    entradas.sort(key=lambda item: item["pontos"], reverse=True)
    return entradas[:limite]


def registrar_pontuacao_ranking(caminho_arquivo, pontos, estado, limite=5):
    """
    Adiciona uma nova pontuação ao ranking, ordena e salva até o limite definido.
    Retorna a lista atualizada do ranking.
    """
    entradas = carregar_ranking(caminho_arquivo, limite=limite * 2)
    entradas.append({"pontos": int(pontos), "estado": estado})
    entradas.sort(key=lambda item: item["pontos"], reverse=True)
    ranking_final = entradas[:limite]

    pasta = os.path.dirname(caminho_arquivo)
    if pasta:
        os.makedirs(pasta, exist_ok=True)

    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        for item in ranking_final:
            arquivo.write(f"{item['pontos']};{item['estado']}\n")

    return ranking_final