import pygame

from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    TITULO_JOGO,
    TAMANHO_CELULA,
    DESLOCAMENTO_Y,
    PONTOS_VITORIA,
    BRANCO,
    PRETO,
    FUNDO,
    PAREDE,
    CHAO,
    AZUL,
    VERDE,
    AMARELO,
    VERMELHO,
    CAMINHO_RECORDE,
    CAMINHO_RANKING,
    MAX_RANKING,
)

from src.mapa import (
    MAPA,
    LINHAS,
    COLUNAS,
    celula_para_pixel,
)

from src.funcoes import (
    iniciar_partida,
    mover_jogador,
    atualizar_estado,
)

from src.dados import (
    salvar_recorde,
    carregar_recorde,
    carregar_ranking,
    registrar_pontuacao_ranking,
)


def desenhar_texto(tela, mensagem, fonte, cor, posicao):
    """
    Exibe um texto na janela.
    """
    imagem = fonte.render(mensagem, True, cor)
    retangulo = imagem.get_rect(center=posicao)
    tela.blit(imagem, retangulo)


def desenhar_mapa(tela):
    """
    Desenha o labirinto na tela.
    """
    for linha in range(LINHAS):
        for coluna in range(COLUNAS):
            x, y = celula_para_pixel(coluna, linha)
            cor = PAREDE if MAPA[linha][coluna] == "1" else CHAO

            pygame.draw.rect(
                tela,
                cor,
                (x, y, TAMANHO_CELULA, TAMANHO_CELULA),
                border_radius=5,
            )


def desenhar_itens(tela, itens, fonte_pequena):
    """
    Desenha os dados espalhados pelo labirinto.
    """
    aparencia = {
        "confiavel": (VERDE, "+"),
        "falso": (AMARELO, "!"),
        "pessoal": (VERMELHO, "X"),
    }

    for item in itens:
        coluna, linha = item["posicao"]
        x, y = celula_para_pixel(coluna, linha)
        cor, simbolo = aparencia[item["tipo"]]

        centro = (
            x + TAMANHO_CELULA // 2,
            y + TAMANHO_CELULA // 2,
        )

        pygame.draw.circle(tela, cor, centro, 13)
        desenhar_texto(tela, simbolo, fonte_pequena, PRETO, centro)


def desenhar_jogador(tela, partida):
    """
    Desenha o robô controlado pelo jogador.
    """
    coluna, linha = partida["jogador"]
    x, y = celula_para_pixel(coluna, linha)

    centro_x = x + TAMANHO_CELULA // 2
    centro_y = y + TAMANHO_CELULA // 2

    # Antena
    pygame.draw.line(
        tela, PRETO, (centro_x, centro_y - 12), (centro_x, centro_y - 18), 2
    )
    pygame.draw.circle(tela, AMARELO, (centro_x, centro_y - 19), 3)

    # Cabeça
    pygame.draw.rect(
        tela, AZUL, (centro_x - 12, centro_y - 13, 24, 17), border_radius=5
    )

    # Olhos
    pygame.draw.circle(tela, BRANCO, (centro_x - 5, centro_y - 7), 3)
    pygame.draw.circle(tela, BRANCO, (centro_x + 5, centro_y - 7), 3)

    # Corpo
    pygame.draw.rect(
        tela, AZUL, (centro_x - 9, centro_y + 5, 18, 12), border_radius=3
    )

    # Braços
    pygame.draw.line(
        tela, PRETO, (centro_x - 9, centro_y + 8), (centro_x - 14, centro_y + 13), 3
    )
    pygame.draw.line(
        tela, PRETO, (centro_x + 9, centro_y + 8), (centro_x + 14, centro_y + 13), 3
    )

    # Pernas
    pygame.draw.line(
        tela, PRETO, (centro_x - 5, centro_y + 17), (centro_x - 7, centro_y + 20), 3
    )
    pygame.draw.line(
        tela, PRETO, (centro_x + 5, centro_y + 17), (centro_x + 7, centro_y + 20), 3
    )


def desenhar_interface(tela, partida, recorde, fonte, fonte_pequena):
    """
    Exibe pontuação, recorde, vidas e tempo.
    """
    pygame.draw.rect(tela, FUNDO, (0, 0, LARGURA_TELA, DESLOCAMENTO_Y))

    desenhar_texto(tela, "CAÇA DADOS", fonte, BRANCO, (100, 25))
    desenhar_texto(
        tela,
        f"Pontos: {partida['pontos']}/{PONTOS_VITORIA}",
        fonte_pequena,
        BRANCO,
        (290, 25),
    )
    desenhar_texto(tela, f"Recorde: {recorde}", fonte_pequena, BRANCO, (440, 25))
    desenhar_texto(
        tela, f"Vidas: {partida['vidas']}", fonte_pequena, BRANCO, (560, 25)
    )
    desenhar_texto(
        tela,
        f"Tempo: {partida['tempo_restante']}s",
        fonte_pequena,
        BRANCO,
        (690, 25),
    )
    desenhar_texto(
        tela,
        "+ confiavel     ! falso     X pessoal",
        fonte_pequena,
        BRANCO,
        (LARGURA_TELA // 2, 58),
    )


def desenhar_tela_inicial(tela, ranking, recorde, fonte, fonte_pequena):
    """
    Exibe a tela inicial com ranking e opções para jogar (R) ou sair (ESC).
    """
    tela.fill(FUNDO)

    desenhar_texto(tela, "CAÇA DADOS", fonte, AZUL, (LARGURA_TELA // 2, 65))
    desenhar_texto(
        tela,
        f"Recorde atual: {recorde}",
        fonte_pequena,
        BRANCO,
        (LARGURA_TELA // 2, 110),
    )

    desenhar_texto(
        tela, "RANKING", fonte_pequena, AMARELO, (LARGURA_TELA // 2, 155)
    )

    if not ranking:
        desenhar_texto(
            tela,
            "Nenhuma pontuacao registrada ainda.",
            fonte_pequena,
            BRANCO,
            (LARGURA_TELA // 2, 235),
        )
    else:
        y_inicial = 195
        espacamento = 36
        for posicao, entrada in enumerate(ranking, start=1):
            cor = VERDE if posicao == 1 else BRANCO
            status = "Vitoria" if entrada["estado"] == "vitoria" else "Derrota"
            texto = f"{posicao}o - {entrada['pontos']} pts ({status})"
            desenhar_texto(
                tela,
                texto,
                fonte_pequena,
                cor,
                (LARGURA_TELA // 2, y_inicial + (posicao - 1) * espacamento),
            )

    desenhar_texto(
        tela,
        "Pressione R para jogar",
        fonte_pequena,
        VERDE,
        (LARGURA_TELA // 2, 455),
    )
    desenhar_texto(
        tela,
        "Pressione ESC para sair",
        fonte_pequena,
        VERMELHO,
        (LARGURA_TELA // 2, 495),
    )


def desenhar_tela_final(tela, estado, pontos, fonte, fonte_pequena):
    """
    Exibe a mensagem de vitória ou derrota.
    """
    tela.fill(FUNDO)

    if estado == "vitoria":
        titulo = "Voce venceu!"
        detalhe = "Voce reuniu dados confiaveis para a IA."
        cor = VERDE
    else:
        titulo = "Fim de jogo!"
        detalhe = "Nem todos os dados eram seguros..."
        cor = VERMELHO

    desenhar_texto(tela, titulo, fonte, cor, (LARGURA_TELA // 2, 215))
    desenhar_texto(tela, detalhe, fonte_pequena, BRANCO, (LARGURA_TELA // 2, 285))
    desenhar_texto(
        tela, f"Pontuacao final: {pontos}", fonte, BRANCO, (LARGURA_TELA // 2, 345)
    )
    desenhar_texto(
        tela,
        "Pressione R para jogar novamente",
        fonte_pequena,
        BRANCO,
        (LARGURA_TELA // 2, 415),
    )
    desenhar_texto(
        tela,
        "Pressione M para voltar ao menu",
        fonte_pequena,
        AMARELO,
        (LARGURA_TELA // 2, 448),
    )
    desenhar_texto(
        tela,
        "Pressione ESC para sair",
        fonte_pequena,
        BRANCO,
        (LARGURA_TELA // 2, 481),
    )


def desenhar_partida(tela, partida, recorde, fonte, fonte_pequena):
    """
    Organiza o desenho de todos os elementos da partida.
    """
    tela.fill(FUNDO)
    desenhar_interface(tela, partida, recorde, fonte, fonte_pequena)
    desenhar_mapa(tela)
    desenhar_itens(tela, partida["itens"], fonte_pequena)
    desenhar_jogador(tela, partida)


def executar_jogo():
    """
    Inicializa o Pygame e executa o loop principal.
    """
    pygame.init()

    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)

    relogio = pygame.time.Clock()
    fonte = pygame.font.SysFont("arial", 36)
    fonte_pequena = pygame.font.SysFont("arial", 17)

    tela_atual = "menu"
    partida = iniciar_partida()
    recorde = carregar_recorde(CAMINHO_RECORDE)
    ranking = carregar_ranking(CAMINHO_RANKING, limite=MAX_RANKING)
    ranking_salvo = False

    rodando = True

    while rodando:
        relogio.tick(FPS)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False

                elif tela_atual == "menu":
                    if evento.key == pygame.K_r:
                        partida = iniciar_partida()
                        ranking_salvo = False
                        tela_atual = "jogo"

                elif tela_atual == "jogo":
                    if partida["estado"] == "jogando":
                        mover_jogador(partida, evento.key)
                    elif evento.key == pygame.K_r:
                        partida = iniciar_partida()
                        ranking_salvo = False
                    elif evento.key == pygame.K_m:
                        tela_atual = "menu"

        if tela_atual == "jogo":
            if partida["estado"] == "jogando":
                atualizar_estado(partida)

            if partida["pontos"] > recorde:
                recorde = partida["pontos"]
                salvar_recorde(CAMINHO_RECORDE, recorde)

            if partida["estado"] in ("vitoria", "derrota") and not ranking_salvo:
                ranking = registrar_pontuacao_ranking(
                    CAMINHO_RANKING,
                    partida["pontos"],
                    partida["estado"],
                    limite=MAX_RANKING,
                )
                ranking_salvo = True

        if tela_atual == "menu":
            desenhar_tela_inicial(
                tela, ranking, recorde, fonte, fonte_pequena
            )
        elif partida["estado"] == "jogando":
            desenhar_partida(
                tela, partida, recorde, fonte_pequena, fonte_pequena
            )
        else:
            desenhar_tela_final(
                tela, partida["estado"], partida["pontos"], fonte, fonte_pequena
            )

        pygame.display.flip()

    pygame.quit()