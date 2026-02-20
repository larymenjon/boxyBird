from settings import (
    ACELERACAO_POR_FASE,
    GAP_TUBO_INICIAL,
    GAP_TUBO_MINIMO,
    INTERVALO_SPAWN_INICIAL,
    INTERVALO_SPAWN_MINIMO,
    PONTOS_POR_FASE,
    REDUCAO_GAP_POR_FASE,
    REDUCAO_INTERVALO_POR_FASE,
    VELOCIDADE_TUBO_INICIAL,
    VELOCIDADE_TUBO_MAXIMA,
)


class GerenciadorFases:
    def __init__(self):
        self.fase = 1
        self.velocidade_tubo = VELOCIDADE_TUBO_INICIAL
        self.gap_tubo = GAP_TUBO_INICIAL
        self.intervalo_spawn = INTERVALO_SPAWN_INICIAL

    def atualizar(self, pontuacao):
        self.fase = 1 + (pontuacao // PONTOS_POR_FASE)
        incremento = max(0, self.fase - 1)
        self.velocidade_tubo = min(
            VELOCIDADE_TUBO_MAXIMA,
            VELOCIDADE_TUBO_INICIAL + (incremento * ACELERACAO_POR_FASE),
        )
        self.gap_tubo = max(
            GAP_TUBO_MINIMO,
            GAP_TUBO_INICIAL - (incremento * REDUCAO_GAP_POR_FASE),
        )
        self.intervalo_spawn = max(
            INTERVALO_SPAWN_MINIMO,
            INTERVALO_SPAWN_INICIAL - (incremento * REDUCAO_INTERVALO_POR_FASE),
        )
