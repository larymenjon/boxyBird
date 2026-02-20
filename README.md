# Boxy Bird

Jogo 2D em Python com pygame.

## Requisitos

- Python 3.11+
- pygame

## Instalação

```bash
pip install -r requirements.txt
```

## Como executar

```bash
cd jogo
python main.py
```

## Controles

- `SPACE` ou `↑`: voar
- `P`: pausar
- `ESC`: voltar/sair
- Menu: `↑/↓` e `ENTER`

## Estrutura

- `jogo/main.py`: entrada do jogo
- `jogo/game.py`: loop principal e estados
- `jogo/player.py`: jogador
- `jogo/pipe.py`: tubos e moedas
- `jogo/menu.py`: menu inicial
- `jogo/pause.py`: tela de pausa
- `jogo/background.py`: fundo/parallax
- `jogo/level_manager.py`: progressão de dificuldade
- `jogo/settings.py`: configurações e caminhos de assets

## Build Windows (opcional)

```bash
build_windows.bat
```

Executável gerado em `dist/`.
