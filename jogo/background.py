import os

import pygame

from settings import ALTURA_TELA, CAMINHO_BACKGROUND, CAMINHO_PARALLAX, LARGURA_TELA


def carregar_imagem(caminho, tamanho=None):
    imagem = pygame.image.load(caminho).convert_alpha()
    if tamanho:
        imagem = pygame.transform.smoothscale(imagem, tamanho)
    return imagem


class Background:
    def __init__(self):
        self.camadas = []
        self._carregar_parallax()
        self.imagem_fallback = None
        if not self.camadas:
            self.imagem_fallback = carregar_imagem(CAMINHO_BACKGROUND, (LARGURA_TELA, ALTURA_TELA))

    def _carregar_parallax(self):
        if not os.path.isdir(CAMINHO_PARALLAX):
            return

        arquivos = sorted(
            os.path.join(CAMINHO_PARALLAX, nome)
            for nome in os.listdir(CAMINHO_PARALLAX)
            if nome.lower().endswith(".png")
        )

        if not arquivos:
            return

        quantidade = len(arquivos)
        for i, caminho in enumerate(arquivos):
            imagem = carregar_imagem(caminho, (LARGURA_TELA, ALTURA_TELA))
            fator = (i + 1) / quantidade
            velocidade = 15 + (fator * 55)
            self.camadas.append({"imagem": imagem, "x": 0.0, "velocidade": velocidade})

    def atualizar(self, dt):
        for camada in self.camadas:
            camada["x"] -= camada["velocidade"] * dt
            if camada["x"] <= -LARGURA_TELA:
                camada["x"] += LARGURA_TELA

    def desenhar(self, tela):
        if self.camadas:
            for camada in self.camadas:
                x = int(camada["x"])
                tela.blit(camada["imagem"], (x, 0))
                tela.blit(camada["imagem"], (x + LARGURA_TELA, 0))
            return

        tela.blit(self.imagem_fallback, (0, 0))
