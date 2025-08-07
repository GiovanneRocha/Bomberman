import pygame
import sys
import random

pygame.init()

# Constantes
LARGURA, ALTURA = 640, 480
TAMANHO_BLOCO = 40
FPS = 60

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
CINZA = (100, 100, 100)
VERDE = (0, 255, 0)

# Tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Bomber Man")
clock = pygame.time.Clock()

# Fonte
fonte = pygame.font.SysFont(None, 36)

# Jogador
jogador = pygame.Rect(40, 40, TAMANHO_BLOCO, TAMANHO_BLOCO)
vidas = 3
pontuacao = 0

# Obstáculos
obstaculos = [pygame.Rect(x * TAMANHO_BLOCO, y * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO)
              for x in range(LARGURA // TAMANHO_BLOCO)
              for y in range(ALTURA // TAMANHO_BLOCO)
              if random.random() < 0.1 and (x, y) != (1, 1)]

# Bombas e explosões
bombas = []
explosoes = []

# Inimigos
inimigos = [pygame.Rect(random.randint(0, LARGURA - TAMANHO_BLOCO),
                        random.randint(0, ALTURA - TAMANHO_BLOCO),
                        TAMANHO_BLOCO, TAMANHO_BLOCO) for _ in range(3)]

def desenhar():
    tela.fill(PRETO)
    pygame.draw.rect(tela, AZUL, jogador)
    for o in obstaculos:
        pygame.draw.rect(tela, CINZA, o)
    for b, _ in bombas:
        pygame.draw.circle(tela, BRANCO, (b.centerx, b.centery), TAMANHO_BLOCO // 4)
    for e in explosoes:
        pygame.draw.rect(tela, VERMELHO, e)
    for inimigo in inimigos:
        pygame.draw.rect(tela, VERDE, inimigo)
    texto = fonte.render(f'Vidas: {vidas}  Pontuação: {pontuacao}', True, BRANCO)
    tela.blit(texto, (10, 10))
    pygame.display.flip()

def mover_jogador(dx, dy):
    novo_pos = jogador.move(dx * TAMANHO_BLOCO, dy * TAMANHO_BLOCO)
    if novo_pos.left >= 0 and novo_pos.right <= LARGURA and novo_pos.top >= 0 and novo_pos.bottom <= ALTURA:
        if not any(novo_pos.colliderect(o) for o in obstaculos):
            jogador.move_ip(dx * TAMANHO_BLOCO, dy * TAMANHO_BLOCO)

def colocar_bomba():
    bomba = pygame.Rect(jogador.centerx - 5, jogador.centery - 5, 10, 10)
    bombas.append((bomba, pygame.time.get_ticks()))

def atualizar_bombas():
    tempo_atual = pygame.time.get_ticks()
    for bomba, tempo in bombas[:]:
        if tempo_atual - tempo > 2000:
            bombas.remove((bomba, tempo))
            criar_explosao(bomba.center)

def criar_explosao(centro):
    x, y = centro
    explosoes.append(pygame.Rect(x - TAMANHO_BLOCO, y - 10, TAMANHO_BLOCO * 3, 20))
    explosoes.append(pygame.Rect(x - 10, y - TAMANHO_BLOCO, 20, TAMANHO_BLOCO * 3))

def atualizar_explosoes():
    global inimigos, pontuacao, vidas
    if explosoes:
        for explosao in explosoes:
            inimigos = [i for i in inimigos if not explosao.colliderect(i)]
            if jogador.colliderect(explosao):
                vidas -= 1
        pontuacao += 10
        pygame.time.delay(300)
        explosoes.clear()

def mover_inimigos():
    for inimigo in inimigos:
        direcao = random.choice([(1,0), (-1,0), (0,1), (0,-1)])
        novo_pos = inimigo.move(direcao[0] * TAMANHO_BLOCO, direcao[1] * TAMANHO_BLOCO)
        if novo_pos.left >= 0 and novo_pos.right <= LARGURA and novo_pos.top >= 0 and novo_pos.bottom <= ALTURA:
            if not any(novo_pos.colliderect(o) for o in obstaculos):
                inimigo.move_ip(direcao[0] * TAMANHO_BLOCO, direcao[1] * TAMANHO_BLOCO)

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                mover_jogador(-1, 0)
            elif evento.key == pygame.K_RIGHT:
                mover_jogador(1, 0)
            elif evento.key == pygame.K_UP:
                mover_jogador(0, -1)
            elif evento.key == pygame.K_DOWN:
                mover_jogador(0, 1)
            elif evento.key == pygame.K_SPACE:
                colocar_bomba()

    atualizar_bombas()
    atualizar_explosoes()
    mover_inimigos()
    desenhar()
    clock.tick(FPS)

    if vidas <= 0:
        print("Game Over")
        pygame.quit()
        sys.exit()
