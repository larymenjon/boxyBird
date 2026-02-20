import os
import sys

LARGURA_TELA = 1280
ALTURA_TELA = 720
FPS = 60

X_JOGADOR = 280
GRAVIDADE_JOGADOR = 1800
IMPULSO_JOGADOR = -620

LARGURA_TUBO = 120
GAP_TUBO_INICIAL = 260
GAP_TUBO_MINIMO = 170
MARGEM_VERTICAL_TUBO = 85

VELOCIDADE_TUBO_INICIAL = 260
VELOCIDADE_TUBO_MAXIMA = 500
INTERVALO_SPAWN_INICIAL = 1.7
INTERVALO_SPAWN_MINIMO = 0.9

PONTOS_POR_FASE = 10
ACELERACAO_POR_FASE = 22
REDUCAO_GAP_POR_FASE = 10
REDUCAO_INTERVALO_POR_FASE = 0.08

VIDAS_INICIAIS = 3


def obter_pasta_base():
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


PASTA_BASE = obter_pasta_base()
PASTA_IMAGENS = os.path.join(PASTA_BASE, "assets", "images")
PASTA_SONS = os.path.join(PASTA_BASE, "assets", "sounds")
PASTA_FONTES = os.path.join(PASTA_BASE, "assets", "fonts")

CAMINHO_PLAYER = os.path.join(PASTA_IMAGENS, "player.png")
CAMINHO_PLAYER_BAT = os.path.join(PASTA_IMAGENS, "bat_sheet.png")
CAMINHO_LIFE_PNG = os.path.join(PASTA_IMAGENS, "life.png")
CAMINHO_LIFE_PBM = os.path.join(PASTA_IMAGENS, "life.pbm")
CAMINHO_LIFE_BMP = os.path.join(PASTA_IMAGENS, "life.bmp")
CAMINHO_COIN = os.path.join(PASTA_IMAGENS, "coin.png")
CAMINHO_TITLE = os.path.join(PASTA_IMAGENS, "title.png")
CAMINHO_ENEMY = os.path.join(PASTA_IMAGENS, "enemy.png")
CAMINHO_TUBE_SVG = os.path.join(PASTA_IMAGENS, "tube.svg")
CAMINHO_TUBE = os.path.join(PASTA_IMAGENS, "tube.png")
CAMINHO_BACKGROUND = os.path.join(PASTA_IMAGENS, "background.png")
CAMINHO_PARALLAX = os.path.join(PASTA_IMAGENS, "parallax")

CAMINHO_HIT = os.path.join(PASTA_SONS, "hit.wav")
CAMINHO_DAMAGE = os.path.join(PASTA_SONS, "damage.mp3")
CAMINHO_COIN_SOM = os.path.join(PASTA_SONS, "coin.mp3")
CAMINHO_LEVELUP = os.path.join(PASTA_SONS, "levelup.mp3")
CAMINHO_GAMEOVER = os.path.join(PASTA_SONS, "gameover.mp3")
CAMINHO_STARTGAME = os.path.join(PASTA_SONS, "startgame.mp3")
CAMINHO_MUSICA_MENU_JOGO = os.path.join(PASTA_SONS, "menu e jogo.mp3")
CAMINHO_FONTE_BANGERS = os.path.join(PASTA_FONTES, "Bangers-Regular.ttf")


def obter_caminho_player():
    for caminho in (CAMINHO_PLAYER, CAMINHO_PLAYER_BAT):
        if os.path.exists(caminho):
            return caminho
    return None


def obter_caminho_life():
    for caminho in (CAMINHO_LIFE_PNG, CAMINHO_LIFE_PBM, CAMINHO_LIFE_BMP):
        if os.path.exists(caminho):
            return caminho
    return None


def verificar_arquivos_obrigatorios():
    obrigatorios = [
        CAMINHO_COIN_SOM,
        CAMINHO_LEVELUP,
        CAMINHO_GAMEOVER,
        CAMINHO_STARTGAME,
        CAMINHO_MUSICA_MENU_JOGO,
        CAMINHO_FONTE_BANGERS,
    ]

    tem_player = obter_caminho_player() is not None
    tem_life = obter_caminho_life() is not None
    tem_obstaculo = any(
        os.path.exists(p) for p in (CAMINHO_TUBE_SVG, CAMINHO_TUBE, CAMINHO_ENEMY)
    )
    tem_background = os.path.exists(CAMINHO_BACKGROUND)
    tem_parallax = os.path.isdir(CAMINHO_PARALLAX) and any(
        n.lower().endswith(".png") for n in os.listdir(CAMINHO_PARALLAX)
    )
    tem_som_dano = os.path.exists(CAMINHO_DAMAGE) or os.path.exists(CAMINHO_HIT)

    faltando = [p for p in obrigatorios if not os.path.exists(p)]

    if not tem_som_dano:
        faltando.append(f"{CAMINHO_DAMAGE} (ou {CAMINHO_HIT})")
    if not tem_player:
        faltando.append(f"{CAMINHO_PLAYER} (ou {CAMINHO_PLAYER_BAT})")
    if not tem_life:
        faltando.append(f"{CAMINHO_LIFE_PNG} (ou {CAMINHO_LIFE_PBM} / {CAMINHO_LIFE_BMP})")
    if not os.path.exists(CAMINHO_COIN):
        faltando.append(CAMINHO_COIN)
    if not os.path.exists(CAMINHO_TITLE):
        faltando.append(CAMINHO_TITLE)
    if not tem_obstaculo:
        faltando.append(f"{CAMINHO_TUBE_SVG} (ou {CAMINHO_TUBE} / {CAMINHO_ENEMY})")
    if not tem_background and not tem_parallax:
        faltando.append(f"{CAMINHO_BACKGROUND} (ou .png em {CAMINHO_PARALLAX})")

    if faltando:
        print("\nERRO: Assets nao encontrados:\n")
        for arquivo in faltando:
            print(f"- {arquivo}")
        print("\nAdicione os arquivos e tente novamente.\n")
        return False

    return True
