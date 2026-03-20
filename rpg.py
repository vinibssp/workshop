import pygame
import sys
import random

# --- Configurações Visuais e de Sistema ---
LARGURA_TELA = 800
ALTURA_TELA = 600
TAMANHO_TILE = 40
FPS = 60

# --- Paleta de Cores NEON (SENAI 4.0 Profissional) ---
PRETO_FUNDO = (10, 10, 15)
AZUL_GRADE = (20, 40, 60)
BRANCO_TEXTO = (240, 240, 255)
VERMELHO_ALERTA = (255, 50, 50)
VERDE_SISTEMA = (50, 255, 150)
AMARELO_DADO = (255, 215, 0)
CIANO_PLAYER = (0, 255, 255)

def desenhar_gradiente_linear(surface, cor1, cor2, rect):
    x1, y1, w, h = rect
    surface_temp = pygame.Surface((w, h), pygame.SRCALPHA)
    for y in range(h):
        ratio = y / h
        r = int(cor1[0] * (1 - ratio) + cor2[0] * ratio)
        g = int(cor1[1] * (1 - ratio) + cor2[1] * ratio)
        b = int(cor1[2] * (1 - ratio) + cor2[2] * ratio)
        pygame.draw.line(surface_temp, (r, g, b), (0, y), (w, y))
    surface.blit(surface_temp, (x1, y1))

class JogoRPGProcedural:
    def __init__(self):
        pygame.init()
        # Inicia em modo janela
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        pygame.display.set_caption("SENAI 4.0 - NEON ROGUELIKE")
        self.clock = pygame.time.Clock()
        self.is_fullscreen = False
        
        # Sistema de Fontes
        font_name = "Consolas" if pygame.font.match_font("Consolas") else None
        self.fonte_titulo = pygame.font.SysFont(font_name, 64, bold=True)
        self.fonte_hud = pygame.font.SysFont(font_name, 26, bold=True)
        self.fonte_sub = pygame.font.SysFont(font_name, 20)
        self.fonte_gameover = pygame.font.SysFont(font_name, 70, bold=True)

        self.nivel = 1
        self.estado = "INTRO"
        self.gerar_mapa_procedural()

    def alternar_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        if self.is_fullscreen:
            # Pega a resolução atual do monitor do usuário
            info = pygame.display.Info()
            self.tela = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
            # Redimensiona a área jogável para o centro da tela
            self.offset_x = (info.current_w - LARGURA_TELA) // 2
            self.offset_y = (info.current_h - ALTURA_TELA) // 2
        else:
            self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
            self.offset_x = 0
            self.offset_y = 0

    def gerar_mapa_procedural(self):
        self.paredes, self.inimigos, self.itens = [], [], []
        self.chaves_coletadas = 0
        self.chaves_necessarias = min(4, 1 + self.nivel // 2)

        cols = LARGURA_TELA // TAMANHO_TILE
        linhas = ALTURA_TELA // TAMANHO_TILE

        matriz = [["#" for _ in range(cols)] for _ in range(linhas)]
        
        x, y = 1, 1
        caminho_livre = set()

        passos_maximos = (cols * linhas) // 3 

        # CORREÇÃO: Escava espaços 2x2 para garantir que você sempre consiga desviar dos inimigos
        for _ in range(passos_maximos):
            dx, dy = random.choice([(0,1), (0,-1), (1,0), (-1,0)])
            nx, ny = x + dx, y + dy
            
            # Mantém longe das bordas externas
            if 1 <= nx < cols - 2 and 1 <= ny < linhas - 2:
                x, y = nx, ny
                # Escava 4 blocos de uma vez (2x2)
                for i in range(2):
                    for j in range(2):
                        matriz[y+i][x+j] = "."
                        caminho_livre.add((x+j, y+i))

        # Organiza os espaços livres da esquerda para a direita, cima para baixo
        caminho_livre = sorted(list(caminho_livre), key=lambda p: p[0] + p[1])
        
        # O jogador sempre nasce no começo do labirinto escavado
        px, py = caminho_livre[0]
        # A saída sempre fica no ponto mais distante escavado
        sx, sy = caminho_livre[-1]

        espacos_vazios = [p for p in caminho_livre if p != (px, py) and p != (sx, sy)]
        random.shuffle(espacos_vazios)

        for _ in range(self.chaves_necessarias):
            if espacos_vazios:
                kx, ky = espacos_vazios.pop()
                matriz[ky][kx] = "K"

        # Adiciona inimigos
        num_inimigos = self.nivel + 2
        for _ in range(num_inimigos):
            if espacos_vazios:
                ex, ey = espacos_vazios.pop()
                matriz[ey][ex] = "E"

        # Constrói os retângulos para colisão (usando offsets para Fullscreen funcionar direito)
        for r in range(linhas):
            for c in range(cols):
                pos_x = c * TAMANHO_TILE
                pos_y = r * TAMANHO_TILE
                rect = pygame.Rect(pos_x, pos_y, TAMANHO_TILE, TAMANHO_TILE)
                
                char = matriz[r][c]
                if char == "#": self.paredes.append(rect)
                elif char == "K": self.itens.append(rect.inflate(-10, -10))
                elif char == "E": self.inimigos.append(rect.inflate(-4, -4))

        self.player = pygame.Rect(px * TAMANHO_TILE, py * TAMANHO_TILE, TAMANHO_TILE, TAMANHO_TILE).inflate(-6, -6)
        self.saida = pygame.Rect(sx * TAMANHO_TILE, sy * TAMANHO_TILE, TAMANHO_TILE, TAMANHO_TILE).inflate(-4, -4)
        
        # Garante que as coordenadas base do mapa estão prontas (offset será aplicado no desenho)
        if not hasattr(self, 'offset_x'):
            self.offset_x = 0
            self.offset_y = 0

    def mover_player(self, dx, dy):
        antiga_pos = self.player.copy()
        self.player.x += dx
        self.player.y += dy

        if any(self.player.colliderect(p) for p in self.paredes): 
            self.player = antiga_pos
            
        if any(self.player.colliderect(e) for e in self.inimigos): 
            self.estado = "FIM"
            self.nivel = 1 # Punição ao morrer: volta ao nível 1
        
        for item in self.itens[:]:
            if self.player.colliderect(item):
                self.itens.remove(item)
                self.chaves_coletadas += 1
        
        if self.player.colliderect(self.saida) and self.chaves_coletadas >= self.chaves_necessarias:
            self.nivel += 1
            self.estado = "TRANSICAO"

    def desenhar_introducao(self):
        self.tela.fill(PRETO_FUNDO)
        # Aplica o offset para centralizar caso esteja em fullscreen
        cx = self.offset_x + LARGURA_TELA // 2
        cy = self.offset_y
        
        txt_titulo = self.fonte_titulo.render("NEON DUNGEON", True, CIANO_PLAYER)
        self.tela.blit(txt_titulo, (cx - txt_titulo.get_width()//2, cy + 50))
        
        txt_sub = self.fonte_sub.render(f"Fase Atual: {self.nivel} | Sobreviva ao Sistema.", True, AZUL_GRADE)
        self.tela.blit(txt_sub, (cx - txt_sub.get_width()//2, cy + 120))

        painel_rect = pygame.Rect(cx - 300, cy + 180, 600, 320)
        desenhar_gradiente_linear(self.tela, (15, 30, 50), (10, 20, 30), painel_rect)
        pygame.draw.rect(self.tela, AZUL_GRADE, painel_rect, 2, border_radius=10)
        
        controles = [
            ("SETAS / WASD:", "Mover o núcleo"),
            ("TECLA F:", "Ativar TELA CHEIA"),
            ("ESPAÇO:", "Executar Módulo"),
            ("TECLA R:", "Resetar a tentativa"),
            ("LEGENDA:", "Ciano=Você | Amarelo=Dado | Vermelho=Vírus")
        ]
        
        for i, (tecla, acao) in enumerate(controles):
            txt_tecla = self.fonte_hud.render(tecla, True, BRANCO_TEXTO)
            txt_acao = self.fonte_sub.render(acao, True, CIANO_PLAYER)
            self.tela.blit(txt_tecla, (painel_rect.x + 40, painel_rect.y + 30 + i*55))
            self.tela.blit(txt_acao, (painel_rect.x + 240, painel_rect.y + 35 + i*55))

        txt_start = self.fonte_hud.render("Pressione ESPAÇO para Iniciar", True, VERDE_SISTEMA)
        self.tela.blit(txt_start, (cx - txt_start.get_width() // 2, cy + 520))

    def desenhar_gameplay(self):
        self.tela.fill(PRETO_FUNDO)
        ox, oy = self.offset_x, self.offset_y

        # Grade e Paredes
        for x in range(0, LARGURA_TELA, TAMANHO_TILE): pygame.draw.line(self.tela, AZUL_GRADE, (ox + x, oy), (ox + x, oy + ALTURA_TELA))
        for y in range(0, ALTURA_TELA, TAMANHO_TILE): pygame.draw.line(self.tela, AZUL_GRADE, (ox, oy + y), (ox + LARGURA_TELA, oy + y))
        
        for p in self.paredes:
            p_offset = p.move(ox, oy)
            desenhar_gradiente_linear(self.tela, (30, 50, 70), (15, 25, 35), p_offset)
            pygame.draw.rect(self.tela, (50, 80, 110), p_offset, 2)

        # Saída, Itens, Inimigos e Jogador
        s_offset = self.saida.move(ox, oy)
        pygame.draw.rect(self.tela, VERDE_SISTEMA, s_offset, 2, border_radius=8)
        pygame.draw.rect(self.tela, (10, 40, 20), s_offset.inflate(-4,-4))

        for i in self.itens:
            i_offset = i.move(ox, oy)
            pts = [(i_offset.centerx, i_offset.top), (i_offset.right, i_offset.centery), (i_offset.centerx, i_offset.bottom), (i_offset.left, i_offset.centery)]
            pygame.draw.polygon(self.tela, AMARELO_DADO, pts)
        
        for e in self.inimigos:
            e_offset = e.move(ox, oy)
            pts = [(e_offset.centerx, e_offset.top), (e_offset.left, e_offset.bottom), (e_offset.right, e_offset.bottom)]
            pygame.draw.polygon(self.tela, VERMELHO_ALERTA, pts)

        p_offset = self.player.move(ox, oy)
        pygame.draw.rect(self.tela, CIANO_PLAYER, p_offset, border_radius=5)
        pygame.draw.rect(self.tela, BRANCO_TEXTO, p_offset.inflate(-6, -6), border_radius=2)

        # HUD
        txt_nivel = self.fonte_hud.render(f"NÍVEL: {self.nivel}", True, BRANCO_TEXTO)
        txt_chaves = self.fonte_hud.render(f"DADOS: {self.chaves_coletadas}/{self.chaves_necessarias}", True, AMARELO_DADO)
        self.tela.blit(txt_nivel, (ox + 10, oy + 10))
        self.tela.blit(txt_chaves, (ox + 10, oy + ALTURA_TELA - 40))

    def desenhar_transicao(self):
        self.tela.fill(PRETO_FUNDO)
        cx = self.offset_x + LARGURA_TELA // 2
        cy = self.offset_y
        
        txt = self.fonte_gameover.render("CONEXÃO ESTABELECIDA", True, VERDE_SISTEMA)
        txt_s = self.fonte_hud.render(f"Avançando para Módulo {self.nivel}... (Pressione ESPAÇO)", True, BRANCO_TEXTO)
        self.tela.blit(txt, (cx - txt.get_width()//2, cy + ALTURA_TELA//2 - 50))
        self.tela.blit(txt_s, (cx - txt_s.get_width()//2, cy + ALTURA_TELA//2 + 40))

    def desenhar_fim(self):
        self.tela.fill(PRETO_FUNDO)
        cx = self.offset_x + LARGURA_TELA // 2
        cy = self.offset_y
        
        txt = self.fonte_gameover.render("FALHA CRÍTICA", True, VERMELHO_ALERTA)
        txt_s = self.fonte_hud.render("Vírus Detectado. Pressione R para reiniciar", True, BRANCO_TEXTO)
        self.tela.blit(txt, (cx - txt.get_width()//2, cy + ALTURA_TELA//2 - 50))
        self.tela.blit(txt_s, (cx - txt_s.get_width()//2, cy + ALTURA_TELA//2 + 40))

# --- Loop Principal ---
jogo = JogoRPGProcedural()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        # Global Hotkeys (Funcionam em qualquer tela)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                jogo.alternar_fullscreen()
            elif event.key == pygame.K_ESCAPE and jogo.is_fullscreen:
                jogo.alternar_fullscreen() # Esc sai do fullscreen
        
        if jogo.estado == "INTRO":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                jogo.estado = "JOGANDO"
                
        elif jogo.estado == "JOGANDO":
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_LEFT, pygame.K_a]: jogo.mover_player(-TAMANHO_TILE, 0)
                if event.key in [pygame.K_RIGHT, pygame.K_d]: jogo.mover_player(TAMANHO_TILE, 0)
                if event.key in [pygame.K_UP, pygame.K_w]: jogo.mover_player(0, -TAMANHO_TILE)
                if event.key in [pygame.K_DOWN, pygame.K_s]: jogo.mover_player(0, TAMANHO_TILE)
                if event.key == pygame.K_r: 
                    jogo.gerar_mapa_procedural()
                if event.key == pygame.K_ESCAPE and not jogo.is_fullscreen: 
                    jogo.estado = "INTRO"

        elif jogo.estado == "TRANSICAO":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                jogo.gerar_mapa_procedural()
                jogo.estado = "JOGANDO"

        elif jogo.estado == "FIM":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                jogo.gerar_mapa_procedural()
                jogo.estado = "INTRO"

    if jogo.estado == "INTRO": jogo.desenhar_introducao()
    elif jogo.estado == "JOGANDO": jogo.desenhar_gameplay()
    elif jogo.estado == "TRANSICAO": jogo.desenhar_transicao()
    elif jogo.estado == "FIM": jogo.desenhar_fim()

    pygame.display.flip()
    jogo.clock.tick(FPS)