import pygame
import random

# --- Configurações de Design (SENAI 4.0) ---
LARGURA_TELA = 400
ALTURA_TELA = 500
TAMANHO_BLOCO = 30
COLUNAS = 10
LINHAS = 15

# Paleta de Cores
AZUL_SENAI = (10, 47, 80)      # Fundo Industrial
VERMELHO_SENAI = (237, 28, 36) # Peças Ativas
BRANCO = (255, 255, 255)       # Grade e Texto
CIANO = (0, 242, 254)          # Peças Fixas

# --- Formatos das Peças (Tetrominos) ---
FORMATOS = [
    [[1, 1, 1, 1]], # I
    [[1, 1], [1, 1]], # O
    [[0, 1, 0], [1, 1, 1]], # T
    [[1, 1, 0], [0, 1, 1]], # S
    [[0, 1, 1], [1, 1, 0]], # Z
    [[1, 0, 0], [1, 1, 1]], # L
    [[0, 0, 1], [1, 1, 1]]  # J
]

class Tetris:
    def __init__(self):
        self.grade = [[(0,0,0) for _ in range(COLUNAS)] for _ in range(LINHAS)]
        self.nova_peca()
        self.game_over = False
        self.pontuacao = 0

    def nova_peca(self):
        self.formato = random.choice(FORMATOS)
        self.cor = VERMELHO_SENAI
        self.x = COLUNAS // 2 - len(self.formato[0]) // 2
        self.y = 0
        if self.validar_movimento(self.x, self.y, self.formato):
            self.game_over = True

    def validar_movimento(self, x, y, formato):
        for r, linha in enumerate(formato):
            for c, valor in enumerate(linha):
                if valor:
                    if x + c < 0 or x + c >= COLUNAS or y + r >= LINHAS or \
                       (y + r >= 0 and self.grade[y + r][x + c] != (0,0,0)):
                        return True
        return False

    def fixar_peca(self):
        for r, linha in enumerate(self.formato):
            for c, valor in enumerate(linha):
                if valor:
                    self.grade[self.y + r][self.x + c] = CIANO
        self.limpar_linhas()
        self.nova_peca()

    def limpar_linhas(self):
        linhas_cheias = [i for i, linha in enumerate(self.grade) if all(bloco != (0,0,0) for bloco in linha)]
        for i in linhas_cheias:
            del self.grade[i]
            self.grade.insert(0, [(0,0,0) for _ in range(COLUNAS)])
            self.pontuacao += 100

    def cair(self):
        if not self.validar_movimento(self.x, self.y + 1, self.formato):
            self.y += 1
        else:
            self.fixar_peca()

# --- Inicialização do Pygame ---
pygame.init()
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("SENAI 4.0 - Módulos de Produção")
clock = pygame.time.Clock()
jogo = Tetris()

# Timer para queda automática
EVENTO_QUEDA = pygame.USEREVENT + 1
pygame.time.set_timer(EVENTO_QUEDA, 500)

executando = True
while executando:
    tela.fill(AZUL_SENAI)
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False
        if evento.type == EVENTO_QUEDA and not jogo.game_over:
            jogo.cair()
        if evento.type == pygame.KEYDOWN and not jogo.game_over:
            if evento.key == pygame.K_LEFT and not jogo.validar_movimento(jogo.x - 1, jogo.y, jogo.formato):
                jogo.x -= 1
            if evento.key == pygame.K_RIGHT and not jogo.validar_movimento(jogo.x + 1, jogo.y, jogo.formato):
                jogo.x += 1
            if evento.key == pygame.K_DOWN:
                jogo.cair()
            if evento.key == pygame.K_UP:
                rotacionada = list(zip(*jogo.formato[::-1]))
                if not jogo.validar_movimento(jogo.x, jogo.y, rotacionada):
                    jogo.formato = rotacionada

    # Desenhar Grade e Peças Fixas
    for r in range(LINHAS):
        for c in range(COLUNAS):
            cor = jogo.grade[r][c]
            pygame.draw.rect(tela, cor if cor != (0,0,0) else (15, 55, 90), 
                             (c * TAMANHO_BLOCO + 50, r * TAMANHO_BLOCO + 50, TAMANHO_BLOCO - 1, TAMANHO_BLOCO - 1))

    # Desenhar Peça Ativa
    if not jogo.game_over:
        for r, linha in enumerate(jogo.formato):
            for c, valor in enumerate(linha):
                if valor:
                    pygame.draw.rect(tela, jogo.cor, 
                                     ((jogo.x + c) * TAMANHO_BLOCO + 50, (jogo.y + r) * TAMANHO_BLOCO + 50, TAMANHO_BLOCO - 1, TAMANHO_BLOCO - 1))

    # Interface (Placar)
    fonte = pygame.font.SysFont("Arial", 24, bold=True)
    texto = fonte.render(f"PONTOS: {jogo.pontuacao}", True, BRANCO)
    tela.blit(texto, (20, 10))

    if jogo.game_over:
        msg = fonte.render("FALHA NO SISTEMA!", True, VERMELHO_SENAI)
        tela.blit(msg, (LARGURA_TELA // 4, ALTURA_TELA // 2))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()