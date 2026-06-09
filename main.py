import pygame, random, math, pyttsx3, threading
from recursos.funcoes import inicializarBancoDeDados, limpar_tela, escreverDados, maior_pontuador
from recursos.trabalho import mostrar_mensagem_pontos

limpar_tela()
inicializarBancoDeDados()
nome_maior, maior_pontos, dataJogada = maior_pontuador()
pygame.init()

try:
    voz = pyttsx3.init()

    voz.setProperty(
        "rate",
        170
    )

except:
    voz = None

while True:
    nome = input("Nickname: ")

    if nome.isalpha():  
        break
    else:
        print("Nickname Inválido!")

tamanho = (1000,700)
pygame.display.set_caption("World Cup - Neymar Game")
icone  = pygame.image.load("bases/icone1.png")
pygame.display.set_icon(icone)
relogio = pygame.time.Clock()
tela = pygame.display.set_mode( tamanho ) 
branco = (255, 255, 255)
preto = (0, 0, 0)

fundo = pygame.image.load("bases/back.jpg")
fundoDead = pygame.image.load("bases/FundoD.jpg")
fundoStart = pygame.image.load("bases/FundoI.jpg")

tacaOriginal = pygame.image.load(
    "bases/icone1.png"
).convert_alpha()

solOriginal = pygame.image.load(
    "bases/sol.png"
).convert_alpha()

tempoSol = 0

tempoTaca = 0

falaInicial = False

neymar = pygame.image.load("bases/Neymar.png")
neymar = pygame.transform.scale(neymar, (200,150))
morteA = pygame.image.load("bases/morte.png")
morteA = pygame.transform.scale(morteA, (180,150))
morteSound = pygame.mixer.Sound("bases/somMorte.wav")
overSound = pygame.mixer.Sound("bases/gameOver.wav")
pygame.mixer.music.load("bases/Som.mp3")
fonteMenu = pygame.font.SysFont("Impact",22, italic=True,) 
 
def jogar():
    global tempoTaca, tempoSol
    fundoMov1 = 0
    fundoMov2 = 1000
    posicaoXPersona = 50
    posicaoYPersona = 60
    movimentoXPersona  = 0
    movimentoYPersona  = 0
    velocidadeMovPersona = 5
    posicaoXMorte = 1000
    posicaoYMorte = 700
    velocidadeMorte = 2
    pontos = 0
    pygame.mixer.Sound.play(morteSound)
    pygame.mixer.music.play(-1)
    dificuldade = 20
    pausado = False

    x_taca = 490
    y_taca = 95

    while True:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                quit()

            elif evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

                if evento.key == pygame.K_SPACE:
                    pausado = not pausado

                elif evento.key == pygame.K_UP:
                    movimentoYPersona = -velocidadeMovPersona

                elif evento.key == pygame.K_DOWN:
                    movimentoYPersona = velocidadeMovPersona

            elif evento.type == pygame.KEYUP:

                if evento.key == pygame.K_UP:
                    movimentoYPersona = 0

                elif evento.key == pygame.K_DOWN:
                    movimentoYPersona = 0


    
        if not pausado:

            posicaoXPersona += movimentoXPersona
            posicaoYPersona += movimentoYPersona

            posicaoXMorte -= velocidadeMorte

        if posicaoXMorte < -125:
            pygame.mixer.Sound.play(morteSound)

            posicaoXMorte = 900

            pontos += 1

            velocidadeMorte += 1

            posicaoYMorte = random.randint(0,650)

        if posicaoXPersona < 0:
            posicaoXPersona = 0

        elif posicaoXPersona > 1000:
            posicaoXPersona = 1000

        if posicaoYPersona < 0:
            posicaoYPersona = 0

        elif posicaoYPersona > 580:
            posicaoYPersona = 580

        tela.fill(branco)

        tela.blit(fundo, (fundoMov1,0))
        tela.blit(fundo, (fundoMov2,0))

        if not pausado:

            fundoMov1 -= 1
            fundoMov2 -= 1

        if fundoMov1 <= -1000:
         fundoMov1 = 1000

        elif fundoMov2 <= -1000:
         fundoMov2 = 1000

        tempoSol += 0.05

        escalaSol = (
            0.80
            +
            math.sin(tempoSol)
            * 0.05
        )

        larguraSol = int(
            solOriginal.get_width()
            * escalaSol
        )

        alturaSol = int(
            solOriginal.get_height()
            * escalaSol
        )

        sol = pygame.transform.smoothscale(
            solOriginal,
            (larguraSol, alturaSol)
        )

        tela.blit(
            sol,
            (
                900 - larguraSol//2,
                80 - alturaSol//2
            )
        )

        tela.blit(neymar,(posicaoXPersona,posicaoYPersona))
        tela.blit(morteA,(posicaoXMorte,posicaoYMorte))

        tempoTaca += 0.08

        escala = 0.08

        largura = int(
            tacaOriginal.get_width()
            * escala
        )

        altura = int(
            tacaOriginal.get_height()
            * escala
        )

        taca = pygame.transform.smoothscale(
            tacaOriginal,
            (largura, altura)
        )

        x_taca = 490 + math.sin(tempoTaca) * 5
        y_taca = 95 + math.cos(tempoTaca) * 5

        tela.blit(
            taca,
            (
                x_taca - largura//2,
                y_taca - altura//2
            )
        )

        rect_persona = pygame.Rect(
            posicaoXPersona + 75,
            posicaoYPersona + 20,
            55,
            105
        )

        rect_morte = pygame.Rect(
            posicaoXMorte + 45,
            posicaoYMorte + 20,
            55,
            105
        )

        if rect_persona.colliderect(rect_morte):

            escreverDados(nome, pontos)

            dead()

            return


        texto = fonteMenu.render(
        "Pontos: " + str(pontos),
        True,
        branco
        )

        tela.blit(texto,(720,20))

        mostrar_mensagem_pontos(
    tela,
    fonteMenu,
    pontos
)

        fontePauseInfo = pygame.font.SysFont(
            "Impact",
            22,
            italic=True
        )

        textoPauseInfo = fontePauseInfo.render(
            "Press Space to Pause Game",
            True,
            branco
        )

        tela.blit(
            textoPauseInfo,
            (370, 20)
        )

        if pausado:

            fontePause = pygame.font.SysFont(
                "Impact",
                100,
                italic=True
            )

            textoPause = fontePause.render(
                "PAUSE",
                True,
                branco
            )

            pauseRect = textoPause.get_rect(
                center=(500,350)
            )

            tela.blit(
                textoPause,
                pauseRect
            )


        pygame.display.update()
        relogio.tick(60)

def dead():

    global nome_maior, maior_pontos, dataJogada
    nome_maior, maior_pontos, dataJogada = maior_pontuador()

    pygame.mixer.music.stop()
    pygame.mixer.Sound.play(overSound)

    fonteBotao = pygame.font.SysFont("Impact", 70, italic=True)

    while True:
        tela.fill(branco)
        tela.blit(fundoDead, (0,0))

        fonteMorte = pygame.font.SysFont("Arial", 18, bold=True, italic=True)

        startTexto = fonteBotao.render(
            "> JOGAR NOVAMENTE <",
            True,
            branco
        )

        startButton = startTexto.get_rect(
            center=(500, 250)
        )

        tela.blit(startTexto, startButton)

        quitTexto = fonteBotao.render(
            "X",
            True,
            branco
        )

        quitButton = quitTexto.get_rect(
            topleft=(940,10)
        )

        jogarN = fonteMorte.render(
            f"> Para jogar novamente, clique no botão JOGAR NOVAMENTE.",
            True,
            branco
        )
        fechar = fonteMorte.render(
            f"> Para fechar o jogo, clique no X no canto superior direito.",
            True,
            branco
        )

        tela.blit(jogarN, (20, 10))
        tela.blit(fechar, (20, 30))
        tela.blit(quitTexto, quitButton)

        fonteRecorde = pygame.font.SysFont(
        "Arial",
        22,
        bold=True,
        italic=True
        )

        recordeTexto = fonteRecorde.render(
            f"Record do Game: {nome_maior} - {maior_pontos} pontos!",
            True,
            branco
        )

        tela.blit(
            recordeTexto,
            (15, 665)
        )

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

            elif evento.type == pygame.MOUSEBUTTONDOWN:

                if startButton.collidepoint(evento.pos):
                    jogar()

                if quitButton.collidepoint(evento.pos):
                    quit()

        pygame.display.update()
        relogio.tick(60)

def start():

    global falaInicial

    if not falaInicial:

        def falar():

            if voz:
                voz.say(
                    f"Bem vindo {nome}"
                )

                voz.runAndWait()

    threading.Thread(
        target=falar,
        daemon=True
    ).start()

    falaInicial = True

    while True:
        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit() 
            
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 170
                    alturaButtonStart  = 35
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 170
                    alturaButtonQuit  = 35

            elif evento.type == pygame.MOUSEBUTTONUP:
                if startButton.collidepoint(evento.pos):
                    jogar()
                if quitButton.collidepoint(evento.pos):
                    quit()
            
        tela.fill(branco)
        tela.blit(fundoStart, (0,0))
        
        fonteBotao = pygame.font.SysFont("Impact", 60,italic=True)

        startTexto = fonteBotao.render(
            "> INICIAR JOGO <",
            True,
            branco
        )

        startButton = startTexto.get_rect(
            topleft=(80,520)
        )

        tela.blit(startTexto, startButton)
        
        fonteX = pygame.font.SysFont("Arial", 60, bold=True)

        quitTexto = fonteX.render("X", True, branco)
        quitButton = quitTexto.get_rect(topleft=(940, 10))
        tela.blit(quitTexto, quitButton)
        
        fonteTitulo = pygame.font.SysFont("Impact", 75, italic=True)
        fonteNome = pygame.font.SysFont("Arial", 35, bold=True, italic=True)
        fonteGame = pygame.font.SysFont("Arial", 30, bold=True, italic=True)
        fonteGame1 = pygame.font.SysFont("Arial", 18, bold=True, italic=True)

        titulo = fonteTitulo.render(
            "SEJA BEM-VINDO!",
            True,
            branco
        )

        mensagem = fonteNome.render(
            f"Bom jogo, {nome}!",
            True,
            branco
        )

        msg = fonteGame.render(
            f"Desvie dos inimigos, ",
            True,
            branco
        )
        
        msg2 = fonteGame.render(
        f"sobreviva o máximo possível",
        True,
        branco
        )

        msg3 = fonteGame.render(
            f"e faça a maior pontuação.",
            True,
            branco
        )

        msg4 = fonteGame.render(
            f"Se encostar, é fim de jogo!",
            True,
            branco
        )

        msg5 = fonteGame1.render(
            f"> Para fechar o jogo, clique no X no canto superior direito.",
            True,
            branco
        )

        msg6 = fonteGame1.render(
            f"> Para começar o jogo, clique no botão INICIAR JOGO.",
            True,
            branco
        )

        msg7 = fonteGame1.render(
            f"> Para jogar, use as setas para cima e para baixo.",
            True,
            branco
        )

        titulo = pygame.transform.scale(titulo, (titulo.get_width(), 200))
        mensagem = pygame.transform.scale(mensagem, (mensagem.get_width(), 65))
        msg = pygame.transform.scale(msg, (msg.get_width(), 55))
        msg2 = pygame.transform.scale(msg2, (msg2.get_width(), 55))
        msg3 = pygame.transform.scale(msg3, (msg3.get_width(), 55))
        msg4 = pygame.transform.scale(msg4, (msg4.get_width(), 55))


        tela.blit(titulo, (30,30))
        tela.blit(mensagem, (80,230))
        tela.blit(msg, (50,315))
        tela.blit(msg2, (50,355))
        tela.blit(msg3, (50,395))
        tela.blit(msg4, (50,435))
        tela.blit(msg5, (20,670))
        tela.blit(msg6, (20,650))
        tela.blit(msg7, (20,630))

        fonteRecorde = pygame.font.SysFont(
         "Arial",
        18,
        bold=True,
        italic=True
)

        recorde = fonteRecorde.render(
            f"Record: {nome_maior} - {maior_pontos} pontos.",
            True,
            branco
        )

        dataRecorde = fonteRecorde.render(
            f"Data/Hora: {dataJogada}",
            True,
            branco
        )

        tela.blit(
            recorde,
            (640, 20)
        )

        tela.blit(
            dataRecorde,
            (640, 40)
        )

        pygame.display.update()
        relogio.tick(60)

start()
