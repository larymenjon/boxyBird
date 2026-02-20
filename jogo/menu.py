import pygame

from fontes import fonte_bangers
from settings import CAMINHO_TITLE, LARGURA_TELA


class Menu:
    def __init__(self):
        self.fonte_texto = fonte_bangers(30)
        self.fonte_controles = fonte_bangers(24)
        self.fonte_opcao = fonte_bangers(42)
        self.opcao_selecionada = 0
        self.opcoes = ["JOGAR", "SAIR"]

        self.img_titulo = pygame.image.load(CAMINHO_TITLE).convert_alpha()
        largura = min(int(LARGURA_TELA * 0.68), self.img_titulo.get_width())
        altura = int(self.img_titulo.get_height() * (largura / max(1, self.img_titulo.get_width())))
        self.img_titulo = pygame.transform.smoothscale(self.img_titulo, (largura, altura))

    def mover_cima(self):
        self.opcao_selecionada = (self.opcao_selecionada - 1) % len(self.opcoes)

    def mover_baixo(self):
        self.opcao_selecionada = (self.opcao_selecionada + 1) % len(self.opcoes)

    def confirmar(self):
        return self.opcoes[self.opcao_selecionada]

    def desenhar(self, tela):
        overlay = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 155))
        tela.blit(overlay, (0, 0))

        subtitulo = self.fonte_texto.render(
            "Use setas para navegar e ENTER para confirmar", True, (230, 230, 230)
        )
        tela.blit(self.img_titulo, self.img_titulo.get_rect(center=(LARGURA_TELA // 2, 160)))
        tela.blit(subtitulo, subtitulo.get_rect(center=(LARGURA_TELA // 2, 250)))

        c1 = self.fonte_controles.render("CONTROLES:", True, (255, 235, 170))
        c2 = self.fonte_controles.render("SPACE - voar", True, (245, 245, 245))
        c3 = self.fonte_controles.render("P - pausar", True, (245, 245, 245))
        c4 = self.fonte_controles.render("ESC - voltar/sair", True, (245, 245, 245))

        tela.blit(c1, c1.get_rect(center=(LARGURA_TELA // 2, 300)))
        tela.blit(c2, c2.get_rect(center=(LARGURA_TELA // 2, 330)))
        tela.blit(c3, c3.get_rect(center=(LARGURA_TELA // 2, 358)))
        tela.blit(c4, c4.get_rect(center=(LARGURA_TELA // 2, 386)))

        for i, opcao in enumerate(self.opcoes):
            selecionada = i == self.opcao_selecionada
            cor = (255, 220, 90) if selecionada else (255, 255, 255)
            prefixo = "> " if selecionada else "  "
            texto = self.fonte_opcao.render(f"{prefixo}{opcao}", True, cor)
            tela.blit(texto, texto.get_rect(center=(LARGURA_TELA // 2, 480 + i * 60)))
