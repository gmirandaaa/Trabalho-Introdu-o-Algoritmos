import pygame
from src.config import ALTURA_TELA, LARGURA_TELA
from src.dados import carregar_ranking, registrar_pontuacao_ranking
from src.funcoes import (
    calcular_pontos,
    contar_itens_por_tipo,
    jogador_perdeu,
    limitar_valor,
    verificar_coleta,
)
from src.jogo import desenhar_tela_inicial


def test_calcular_pontos():
    """Deve somar corretamente os pontos atuais com os pontos ganhos."""
    assert calcular_pontos(10, 5) == 15


def test_jogador_perdeu_com_zero_vidas():
    """Deve indicar derrota quando o total de vidas chega a zero."""
    assert jogador_perdeu(0) is True


def test_jogador_nao_perdeu_com_vidas():
    """Nao deve indicar derrota quando o jogador ainda tem vidas."""
    assert jogador_perdeu(3) is False


def test_limitar_valor_abaixo_do_minimo():
    """Deve retornar o limite minimo quando o valor informado for menor."""
    assert limitar_valor(-5, 0, 100) == 0


def test_limitar_valor_acima_do_maximo():
    """Deve retornar o limite maximo quando o valor informado for maior."""
    assert limitar_valor(150, 0, 100) == 100


def test_limitar_valor_dentro_do_intervalo():
    """Deve manter o valor original quando ele ja estiver no intervalo."""
    assert limitar_valor(50, 0, 100) == 50


def test_garante_ao_menos_um_item_confiavel_apos_coleta(monkeypatch):
    """Se o unico item confiavel for coletado, o novo item deve nascer confiavel."""
    monkeypatch.setattr(
        "src.funcoes.obter_posicoes_livres", lambda: [(2, 1), (3, 1)]
    )
    monkeypatch.setattr(
        "src.funcoes.random.choices", lambda *args, **kwargs: ["pessoal"]
    )

    partida = {
        "jogador": (2, 1),
        "itens": [{"posicao": (2, 1), "tipo": "confiavel"}],
        "pontos": 0,
        "vidas": 3,
    }

    verificar_coleta(partida)

    assert partida["pontos"] == 10
    assert contar_itens_por_tipo(partida["itens"], "confiavel") >= 1


def test_ranking_ordena_e_limita(tmp_path):
    """Deve salvar pontuacoes em ordem decrescente e respeitar o limite."""
    arquivo = tmp_path / "ranking.txt"

    registrar_pontuacao_ranking(str(arquivo), 40, "derrota", limite=3)
    registrar_pontuacao_ranking(str(arquivo), 100, "vitoria", limite=3)
    registrar_pontuacao_ranking(str(arquivo), 70, "derrota", limite=3)
    ranking = registrar_pontuacao_ranking(str(arquivo), 85, "derrota", limite=3)

    assert [item["pontos"] for item in ranking] == [100, 85, 70]
    assert carregar_ranking(str(arquivo), limite=3)[0]["estado"] == "vitoria"


def test_desenhar_tela_inicial_com_e_sem_ranking():
    """Deve renderizar a tela inicial sem erros com ranking vazio ou preenchido."""
    pygame.init()
    pygame.font.init()

    try:
        tela = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
        fonte = pygame.font.SysFont("arial", 36)
        fonte_pequena = pygame.font.SysFont("arial", 17)

        desenhar_tela_inicial(tela, [], 0, fonte, fonte_pequena)
        desenhar_tela_inicial(
            tela,
            [{"pontos": 100, "estado": "vitoria"}],
            100,
            fonte,
            fonte_pequena,
        )
    finally:
        pygame.font.quit()
        pygame.quit()