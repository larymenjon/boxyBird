import io
import os
import random

import pygame

from background import carregar_imagem
from settings import (
    ALTURA_TELA,
    CAMINHO_COIN,
    CAMINHO_ENEMY,
    CAMINHO_TUBE,
    CAMINHO_TUBE_SVG,
    GAP_TUBO_INICIAL,
    LARGURA_TUBO,
    MARGEM_VERTICAL_TUBO,
)


def carregar_textura_tubo():
    if os.path.exists(CAMINHO_TUBE_SVG):
        try:
            return pygame.image.load(CAMINHO_TUBE_SVG).convert_alpha()
        except pygame.error:
            try:
                import cairosvg  # type: ignore

                png_bytes = cairosvg.svg2png(url=CAMINHO_TUBE_SVG)
                return pygame.image.load(io.BytesIO(png_bytes)).convert_alpha()
            except Exception as exc:
                raise RuntimeError(
                    "Nao foi possivel carregar tube.svg. Instale cairosvg ou use tube.png."
                ) from exc

    if os.path.exists(CAMINHO_TUBE):
        return carregar_imagem(CAMINHO_TUBE)

    return carregar_imagem(CAMINHO_ENEMY)


class ParTubos:
    textura_tubo_cache = None
    img_moeda_cache = None

    def __init__(self, x_inicial, gap=GAP_TUBO_INICIAL):
        self.x = float(x_inicial)
        self.gap = gap
        self.contabilizado = False
        self.moeda_coletada = False

        if ParTubos.textura_tubo_cache is None:
            ParTubos.textura_tubo_cache = carregar_textura_tubo()
        textura = ParTubos.textura_tubo_cache

        altura_bloco = int(LARGURA_TUBO * (textura.get_height() / max(1, textura.get_width())))
        altura_bloco = max(24, min(160, altura_bloco))
        self.bloco = pygame.transform.smoothscale(textura, (LARGURA_TUBO, altura_bloco))

        if ParTubos.img_moeda_cache is None:
            moeda = carregar_imagem(CAMINHO_COIN)
            ParTubos.img_moeda_cache = pygame.transform.smoothscale(moeda, (40, 40))
        self.img_moeda = ParTubos.img_moeda_cache

        limite_superior = MARGEM_VERTICAL_TUBO + (gap // 2)
        limite_inferior = ALTURA_TELA - MARGEM_VERTICAL_TUBO - (gap // 2)
        self.centro_gap_y = random.randint(limite_superior, limite_inferior)

    @property
    def rect_topo(self):
        altura_topo = self.centro_gap_y - (self.gap // 2)
        return pygame.Rect(int(self.x), 0, LARGURA_TUBO, altura_topo)

    @property
    def rect_base(self):
        topo_base = self.centro_gap_y + (self.gap // 2)
        return pygame.Rect(int(self.x), topo_base, LARGURA_TUBO, ALTURA_TELA - topo_base)

    @property
    def rect_moeda(self):
        return self.img_moeda.get_rect(center=(int(self.x) + (LARGURA_TUBO // 2), self.centro_gap_y))

    def atualizar(self, dt, velocidade):
        self.x -= velocidade * dt

    def saiu_da_tela(self):
        return self.x + LARGURA_TUBO < 0

    def _desenhar_coluna(self, tela, rect, baixo_para_cima=False):
        if rect.height <= 0:
            return

        h = self.bloco.get_height()
        y = rect.bottom - h if baixo_para_cima else rect.top

        while True:
            if baixo_para_cima and y < rect.top:
                break
            if not baixo_para_cima and y >= rect.bottom:
                break

            destino = pygame.Rect(rect.x, y, LARGURA_TUBO, h)
            area = pygame.Rect(0, 0, LARGURA_TUBO, h)

            if destino.top < rect.top:
                corte = rect.top - destino.top
                destino.top = rect.top
                destino.height -= corte
                area.top += corte
                area.height -= corte

            if destino.bottom > rect.bottom:
                corte = destino.bottom - rect.bottom
                destino.height -= corte
                area.height -= corte

            if destino.height > 0 and area.height > 0:
                tela.blit(self.bloco, destino, area)

            y = y - h if baixo_para_cima else y + h

    def desenhar(self, tela):
        self._desenhar_coluna(tela, self.rect_topo, baixo_para_cima=True)
        self._desenhar_coluna(tela, self.rect_base, baixo_para_cima=False)
        if not self.moeda_coletada:
            tela.blit(self.img_moeda, self.rect_moeda)

    def colide_com_jogador(self, jogador):
        hitbox = jogador.get_hitbox()
        return self.rect_topo.colliderect(hitbox) or self.rect_base.colliderect(hitbox)

    def coletar_moeda(self, jogador):
        if self.moeda_coletada:
            return False
        if self.rect_moeda.colliderect(jogador.get_hitbox()):
            self.moeda_coletada = True
            return True
        return False
