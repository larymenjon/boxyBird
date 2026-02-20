import pygame

from fontes import fonte_bangers
from settings import ALTURA_TELA, LARGURA_TELA


class PauseOverlay:
    def __init__(self):
        self.fonte_titulo = fonte_bangers(62)
        self.fonte_texto = fonte_bangers(30)

    def desenhar(self, tela):
        overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render("PAUSADO", True, (255, 255, 255))
        texto = self.fonte_texto.render("Pressione P para continuar", True, (240, 240, 240))

        tela.blit(titulo, titulo.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 30)))
        tela.blit(texto, texto.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 30)))
