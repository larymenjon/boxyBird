import os

import pygame

from background import carregar_imagem
from settings import (
    ALTURA_TELA,
    CAMINHO_PLAYER_BAT,
    GRAVIDADE_JOGADOR,
    IMPULSO_JOGADOR,
    X_JOGADOR,
    obter_caminho_player,
)


class Jogador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.tamanho_sprite = 60
        self.frames = self._carregar_frames()
        self.frame_index = 0
        self.tempo_animacao = 0.0
        self.frame_atual = self.frames[0]
        self.image = self.frame_atual
        self.rect = self.image.get_rect()
        self.y = ALTURA_TELA * 0.5
        self.velocidade_y = 0.0
        self.rect.center = (X_JOGADOR, int(self.y))

    def _carregar_frames(self):
        caminho_player = obter_caminho_player()
        if caminho_player is None:
            raise FileNotFoundError("Nenhuma imagem de player encontrada em assets/images.")

        if os.path.basename(caminho_player).lower() == os.path.basename(CAMINHO_PLAYER_BAT).lower():
            sheet = pygame.image.load(caminho_player).convert_alpha()
            largura_total = sheet.get_width()
            altura_total = sheet.get_height()
            quantidade_frames = 4

            for tentativa in (8, 6, 5, 4):
                if largura_total % tentativa == 0:
                    quantidade_frames = tentativa
                    break

            largura_frame = largura_total // quantidade_frames
            frames = []
            for i in range(quantidade_frames):
                origem = pygame.Rect(i * largura_frame, 0, largura_frame, altura_total)
                frame = pygame.Surface((largura_frame, altura_total), pygame.SRCALPHA)
                frame.blit(sheet, (0, 0), origem)
                frame = pygame.transform.smoothscale(frame, (self.tamanho_sprite, self.tamanho_sprite))
                frames.append(frame)
            return frames

        return [carregar_imagem(caminho_player, (self.tamanho_sprite, self.tamanho_sprite))]

    def pular(self):
        self.velocidade_y = IMPULSO_JOGADOR

    def get_hitbox(self):
        largura = int(self.rect.width * 0.62)
        altura = int(self.rect.height * 0.58)
        return pygame.Rect(
            self.rect.centerx - (largura // 2),
            self.rect.centery - (altura // 2),
            largura,
            altura,
        )

    def update(self, dt):
        self.tempo_animacao += dt
        if len(self.frames) > 1 and self.tempo_animacao >= 0.08:
            self.tempo_animacao = 0.0
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.frame_atual = self.frames[self.frame_index]

        self.velocidade_y += GRAVIDADE_JOGADOR * dt
        self.y += self.velocidade_y * dt

        angulo = max(-30, min(35, -self.velocidade_y * 0.05))
        self.image = pygame.transform.rotozoom(self.frame_atual, angulo, 1.0)
        self.rect = self.image.get_rect(center=(X_JOGADOR, int(self.y)))

        limite_topo = self.rect.height // 2
        limite_base = ALTURA_TELA - (self.rect.height // 2)
        if self.y < limite_topo:
            self.y = limite_topo
            self.velocidade_y = 0.0
        elif self.y > limite_base:
            self.y = limite_base
            self.velocidade_y = 0.0
        self.rect.centery = int(self.y)
