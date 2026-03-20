import pygame
import sys

# --- Configurações Visuais ---
LARGURA, ALTURA = 450, 500 # Aumentei 50px para o rodapé de status
LINHA_ESPESSURA = 10
ESPACO = 45
RAIO_O = 50
LARGURA_X = 20

# Cores SENAI 4.0
AZUL_FUNDO = (10, 47, 80)
BRANCO_SENAI = (255, 255, 255)
VERMELHO_SENAI = (237, 28, 36)
CIANO_SENAI = (0, 242, 254)
CINZA_OVERLAY = (5, 20, 35)

# --- Inicialização ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("SENAI 4.0 - Validação de Sistema")
fonte = pygame.font.SysFont("Arial", 30, bold=True)
fonte_grande = pygame.font.SysFont("Impact", 50)

tabuleiro = [[0 for _ in range(3)] for _ in range(3)]
jogador = 1 
fim_de_jogo = False
mensagem_final = ""

def desenhar_linhas():
    tela.fill(AZUL_FUNDO)
    # Linhas da Grade
    pygame.draw.line(tela, BRANCO_SENAI, (150, 10), (150, 440), LINHA_ESPESSURA)
    pygame.draw.line(tela, BRANCO_SENAI, (300, 10), (300, 440), LINHA_ESPESSURA)
    pygame.draw.line(tela, BRANCO_SENAI, (10, 150), (440, 150), LINHA_ESPESSURA)
    pygame.draw.line(tela, BRANCO_SENAI, (10, 300), (440, 300), LINHA_ESPESSURA)

def desenhar_figuras():
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == 1:
                # X Vermelho
                pygame.draw.line(tela, VERMELHO_SENAI, (coluna * 150 + ESPACO, linha * 150 + ESPACO), 
                                 (coluna * 150 + 150 - ESPACO, linha * 150 + 150 - ESPACO), LARGURA_X)
                pygame.draw.line(tela, VERMELHO_SENAI, (coluna * 150 + ESPACO, linha * 150 + 150 - ESPACO), 
                                 (coluna * 150 + 150 - ESPACO, linha * 150 + ESPACO), LARGURA_X)
            elif tabuleiro[linha][coluna] == 2:
                # O Ciano
                pygame.draw.circle(tela, CIANO_SENAI, (int(coluna * 150 + 75), int(linha * 150 + 75)), RAIO_O, LINHA_ESPESSURA)

def verificar_vitoria(j):
    for i in range(3):
        if tabuleiro[i][0] == tabuleiro[i][1] == tabuleiro[i][2] == j: return True
        if tabuleiro[0][i] == tabuleiro[1][i] == tabuleiro[2][i] == j: return True
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] == j: return True
    if tabuleiro[2][0] == tabuleiro[1][1] == tabuleiro[0][2] == j: return True
    return False

def tabuleiro_cheio():
    for linha in tabuleiro:
        if 0 in linha: return False
    return True

def exibir_tela_vitoria(texto, cor):
    # Desenha um retângulo semi-transparente (Simulado com cor sólida escura no Pygame simples)
    surface_overlay = pygame.Surface((LARGURA, ALTURA))
    surface_overlay.set_alpha(200) # Transparência
    surface_overlay.fill(CINZA_OVERLAY)
    tela.blit(surface_overlay, (0,0))

    # Mensagens
    txt_vitoria = fonte_grande.render(texto, True, cor)
    txt_reset = fonte.render("Pressione 'R' para Reiniciar", True, BRANCO_SENAI)
    
    tela.blit(txt_vitoria, (LARGURA // 2 - txt_vitoria.get_width() // 2, ALTURA // 2 - 50))
    tela.blit(txt_reset, (LARGURA // 2 - txt_reset.get_width() // 2, ALTURA // 2 + 30))

# --- Loop Principal ---
desenhar_linhas()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not fim_de_jogo:
            lin = event.pos[1] // 150
            col = event.pos[0] // 150

            if lin < 3 and col < 3 and tabuleiro[lin][col] == 0:
                tabuleiro[lin][col] = jogador
                
                if verificar_vitoria(jogador):
                    mensagem_final = f"JOGADOR {jogador} VENCEU!"
                    cor_final = VERMELHO_SENAI if jogador == 1 else CIANO_SENAI
                    fim_de_jogo = True
                elif tabuleiro_cheio():
                    mensagem_final = "SISTEMA EM EMPATE!"
                    cor_final = BRANCO_SENAI
                    fim_de_jogo = True
                
                jogador = jogador % 2 + 1
                desenhar_figuras()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                tabuleiro = [[0 for _ in range(3)] for _ in range(3)]
                fim_de_jogo = False
                jogador = 1
                desenhar_linhas()

    if fim_de_jogo:
        exibir_tela_vitoria(mensagem_final, cor_final)

    pygame.display.update()