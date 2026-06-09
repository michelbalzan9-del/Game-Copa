import pygame

def mostrar_mensagem_pontos(tela, fonte, pontos):

    if pontos < 5:
        mensagem = "Apenas começando..."

    elif pontos < 10:
        mensagem = "Boa, continue!"

    elif pontos < 15:
        mensagem = "Tá voando!"

    elif pontos < 20:
        mensagem = "Craque da bola!"

    else:
        mensagem = "Lenda da Copa!"

    fonte_msg = pygame.font.SysFont(
        "Impact",
        22,
        italic=True
    )
    texto = fonte_msg.render(
        mensagem,
        True,
        (255, 255, 255)
    )

    tela.blit(texto, (100, 20))