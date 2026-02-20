from game import Jogo
from settings import verificar_arquivos_obrigatorios


def main():
    if not verificar_arquivos_obrigatorios():
        return

    jogo = Jogo()
    jogo.executar()


if __name__ == "__main__":
    main()
