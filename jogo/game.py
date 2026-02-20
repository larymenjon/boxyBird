import os
import sys

import pygame

from background import Background
from fontes import fonte_bangers
from level_manager import GerenciadorFases
from menu import Menu
from pause import PauseOverlay
from pipe import ParTubos
from player import Jogador
from settings import (
    ALTURA_TELA,
    CAMINHO_COIN_SOM,
    CAMINHO_DAMAGE,
    CAMINHO_GAMEOVER,
    CAMINHO_HIT,
    CAMINHO_MUSICA_MENU_JOGO,
    CAMINHO_STARTGAME,
    FPS,
    LARGURA_TELA,
    LARGURA_TUBO,
    VIDAS_INICIAIS,
    obter_caminho_life,
)


class Jogo:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Boxy Bird")

        self.fonte_hud = fonte_bangers(30)
        self.fonte_titulo = fonte_bangers(64)
        self.fonte_texto = fonte_bangers(30)

        self.background = Background()
        self.menu = Menu()
        self.pause_overlay = PauseOverlay()

        caminho_som_dano = CAMINHO_DAMAGE if os.path.exists(CAMINHO_DAMAGE) else CAMINHO_HIT
        self.som_hit = pygame.mixer.Sound(caminho_som_dano)
        self.som_coin = pygame.mixer.Sound(CAMINHO_COIN_SOM)
        self.som_gameover = pygame.mixer.Sound(CAMINHO_GAMEOVER)
        self.som_startgame = pygame.mixer.Sound(CAMINHO_STARTGAME)

        pygame.mixer.music.load(CAMINHO_MUSICA_MENU_JOGO)
        pygame.mixer.music.set_volume(0.45)
        pygame.mixer.music.play(-1)

        self.img_life = pygame.image.load(obter_caminho_life()).convert_alpha()
        self.img_life = pygame.transform.smoothscale(self.img_life, (34, 34))

        self.estado = "menu"
        self.resetar_jogo()

    def resetar_jogo(self):
        self.vidas = VIDAS_INICIAIS
        self.pontuacao = 0
        self.jogador = Jogador()
        self.fases = GerenciadorFases()
        self.tubos = []
        self.tempo_spawn = 0.0
        self.tempo_sobrevivido = 0.0
        self.tempo_invencivel = 0.0
        self.tempo_pisca = 0.0
        self.jogador_visivel = True

    def processar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False

            if evento.type == pygame.KEYDOWN:
                if self.estado == "menu":
                    if evento.key in (pygame.K_UP, pygame.K_w):
                        self.menu.mover_cima()
                    elif evento.key in (pygame.K_DOWN, pygame.K_s):
                        self.menu.mover_baixo()
                    elif evento.key == pygame.K_RETURN:
                        if self.menu.confirmar() == "JOGAR":
                            self.som_startgame.play()
                            self.resetar_jogo()
                            self.estado = "jogando"
                        else:
                            return False
                    elif evento.key == pygame.K_ESCAPE:
                        return False

                elif self.estado == "jogando":
                    if evento.key in (pygame.K_SPACE, pygame.K_UP):
                        self.jogador.pular()
                    elif evento.key == pygame.K_p:
                        self.estado = "pausado"
                    elif evento.key == pygame.K_ESCAPE:
                        self.estado = "menu"

                elif self.estado == "pausado":
                    if evento.key == pygame.K_p:
                        self.estado = "jogando"
                    elif evento.key == pygame.K_ESCAPE:
                        self.estado = "menu"

                elif self.estado == "game_over":
                    if evento.key == pygame.K_RETURN:
                        self.estado = "menu"
                    elif evento.key == pygame.K_ESCAPE:
                        return False

        return True

    def _registrar_colisao(self):
        if self.tempo_invencivel > 0:
            return

        self.vidas -= 1
        self.som_hit.play()

        if self.vidas <= 0:
            self.som_gameover.play()
            self.estado = "game_over"
            return

        self.tempo_invencivel = 1.1
        self.tempo_pisca = 0.0
        self.jogador_visivel = False

    def atualizar(self, dt):
        self.background.atualizar(dt)

        if self.estado != "jogando":
            return

        if self.tempo_invencivel > 0:
            self.tempo_invencivel = max(0.0, self.tempo_invencivel - dt)
            self.tempo_pisca += dt
            if self.tempo_pisca >= 0.08:
                self.tempo_pisca = 0.0
                self.jogador_visivel = not self.jogador_visivel
            if self.tempo_invencivel == 0:
                self.jogador_visivel = True

        self.tempo_sobrevivido += dt
        self.fases.atualizar(self.pontuacao)
        self.jogador.update(dt)

        self.tempo_spawn += dt
        while self.tempo_spawn >= self.fases.intervalo_spawn:
            self.tempo_spawn -= self.fases.intervalo_spawn
            self.tubos.append(ParTubos(LARGURA_TELA + 10, gap=self.fases.gap_tubo))

        for tubo in self.tubos:
            tubo.atualizar(dt, self.fases.velocidade_tubo)

            if (not tubo.contabilizado) and (tubo.x + LARGURA_TUBO < self.jogador.rect.centerx):
                tubo.contabilizado = True
                self.pontuacao += 1

            if tubo.coletar_moeda(self.jogador):
                self.pontuacao += 10
                self.som_coin.play()

        self.tubos = [tubo for tubo in self.tubos if not tubo.saiu_da_tela()]

        for tubo in self.tubos:
            if tubo.colide_com_jogador(self.jogador):
                self._registrar_colisao()
                return

    def formatar_tempo(self, segundos):
        total = int(segundos)
        minutos = total // 60
        resto = total % 60
        return f"{minutos:02d}:{resto:02d}"

    def desenhar_hud(self):
        texto_pontos = self.fonte_hud.render(f"Pontos: {self.pontuacao}", True, (255, 255, 255))
        texto_tempo = self.fonte_hud.render(
            f"Tempo: {self.formatar_tempo(self.tempo_sobrevivido)}", True, (255, 255, 255)
        )

        self.tela.blit(texto_pontos, (20, 15))
        self.tela.blit(texto_tempo, (20, 85))
        for i in range(self.vidas):
            self.tela.blit(self.img_life, (20 + (i * 40), 50))

    def desenhar_game_over(self):
        overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        self.tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render("GAME OVER", True, (255, 80, 80))
        pontos = self.fonte_texto.render(f"Pontuacao final: {self.pontuacao}", True, (255, 255, 255))
        tempo = self.fonte_texto.render(
            f"Tempo sobrevivido: {self.formatar_tempo(self.tempo_sobrevivido)}", True, (255, 255, 255)
        )
        reiniciar = self.fonte_texto.render("ENTER: voltar ao menu", True, (255, 255, 255))
        sair = self.fonte_texto.render("ESC: sair", True, (220, 220, 220))

        self.tela.blit(titulo, titulo.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 95)))
        self.tela.blit(pontos, pontos.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 25)))
        self.tela.blit(tempo, tempo.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 15)))
        self.tela.blit(reiniciar, reiniciar.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 80)))
        self.tela.blit(sair, sair.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 120)))

    def desenhar(self):
        self.background.desenhar(self.tela)

        if self.estado == "menu":
            self.menu.desenhar(self.tela)
        else:
            for tubo in self.tubos:
                tubo.desenhar(self.tela)

            if self.jogador_visivel:
                self.tela.blit(self.jogador.image, self.jogador.rect)
            self.desenhar_hud()

            if self.estado == "pausado":
                self.pause_overlay.desenhar(self.tela)
            if self.estado == "game_over":
                self.desenhar_game_over()

        pygame.display.flip()

    def executar(self):
        rodando = True
        while rodando:
            dt = self.clock.tick(FPS) / 1000.0
            rodando = self.processar_eventos()
            self.atualizar(dt)
            self.desenhar()

        pygame.quit()
        sys.exit()
