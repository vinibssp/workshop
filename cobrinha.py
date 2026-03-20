from tkinter import *
import random
from tkinter import font as tkFont

# --- Configurações Iniciais do Jogo ---
LARGURA_JOGO = 640  # Aumentado levemente para acomodar o placar interno
ALTURA_JOGO = 640
VELOCIDADE = 90     # Um pouco mais rápido para fluidez
ESPACO_TAMANHO = 20
PARTES_CORPO = 4    # Começa um pouco maior

# --- Paleta de Cores SENAI 4.0 PROFISSIONAL ---
COR_FUNDO_BASE = "#051A2B"   # Azul Quase Preto (Fundo Profundo)
COR_GRADE_LINHA = "#0D3150" # Azul Grade (Sutil)
COR_COBRA_CABECA = "#FF4500" # Laranja Avermelhado Vibrante (Foco)
COR_COBRA_CORPO = "#ED1C24"  # Vermelho SENAI (Corpo)
COR_COMIDA = "#00F2FE"       # Ciano Elétrico (Ponto de Dados/Energia)
COR_TEXTO_PLACAR = "#FFFFFF" # Branco Puro
COR_GAME_OVER = "#FFD700"    # Dourado (Para contraste no Game Over)

class Cobra:
    def __init__(self):
        self.tamanho_corpo = PARTES_CORPO
        self.coordenadas = []
        self.quadrados = []

        # Posição inicial centralizada
        start_x = (LARGURA_JOGO // (2 * ESPACO_TAMANHO)) * ESPACO_TAMANHO
        start_y = (ALTURA_JOGO // (2 * ESPACO_TAMANHO)) * ESPACO_TAMANHO

        for i in range(0, PARTES_CORPO):
            self.coordenadas.append([start_x, start_y])

        # Cria os segmentos da cobra com visual melhorado
        for i, (x, y) in enumerate(self.coordenadas):
            # A cabeça é de uma cor diferente
            cor = COR_COBRA_CABECA if i == 0 else COR_COBRA_CORPO
            
            # Usamos rounded rectangles (ovals pequenos) para suavizar
            quadrado = canvas.create_oval(x + 2, y + 2, x + ESPACO_TAMANHO - 2, 
                                        y + ESPACO_TAMANHO - 2, fill=cor, 
                                        outline="#000000", width=1, tag="cobra")
            self.quadrados.append(quadrado)

class Comida:
    def __init__(self):
        self.nova_posicao()

    def nova_posicao(self):
        # Gera uma posição aleatória longe das bordas e do placar
        x = random.randint(2, (LARGURA_JOGO // ESPACO_TAMANHO) - 3) * ESPACO_TAMANHO
        y = random.randint(4, (ALTURA_JOGO // ESPACO_TAMANHO) - 3) * ESPACO_TAMANHO
        self.coordenadas = [x, y]
        
        # Cria a comida como um ponto de dados brilhante (ciano com brilho interno)
        canvas.delete("comida") # Remove a antiga
        canvas.create_oval(x + 3, y + 3, x + ESPACO_TAMANHO - 3, 
                           y + ESPACO_TAMANHO - 3, fill=COR_COMIDA, 
                           outline="#FFFFFF", width=2, tag="comida")

def desenhar_grade():
    # Desenha uma grade sutil no fundo
    for x in range(0, LARGURA_JOGO, ESPACO_TAMANHO):
        canvas.create_line(x, 0, x, ALTURA_JOGO, fill=COR_GRADE_LINHA, width=1, tag="grade")
    for y in range(0, ALTURA_JOGO, ESPACO_TAMANHO):
        canvas.create_line(0, y, LARGURA_JOGO, y, fill=COR_GRADE_LINHA, width=1, tag="grade")

def proximo_turno(cobra, comida):
    x, y = cobra.coordenadas[0] # Posição da cabeça

    if direcao == "up": y -= ESPACO_TAMANHO
    elif direcao == "down": y += ESPACO_TAMANHO
    elif direcao == "left": x -= ESPACO_TAMANHO
    elif direcao == "right": x += ESPACO_TAMANHO

    # Insere a nova posição da cabeça
    cobra.coordenadas.insert(0, (x, y))
    
    # Desenha a nova cabeça (suavizada)
    quadrado = canvas.create_oval(x + 2, y + 2, x + ESPACO_TAMANHO - 2, 
                                 y + ESPACO_TAMANHO - 2, fill=COR_COBRA_CABECA, 
                                 outline="#000000", width=1)
    cobra.quadrados.insert(0, quadrado)

    # Atualiza a cor da 'antiga cabeça' para a cor do corpo
    if len(cobra.quadrados) > 1:
        canvas.itemconfig(cobra.quadrados[1], fill=COR_COBRA_CORPO)

    # Verifica se a cobra comeu a comida
    if x == comida.coordenadas[0] and y == comida.coordenadas[1]:
        global score
        score += 1
        atualizar_placar()
        comida.nova_posicao() # Cria uma nova comida
    else:
        # Se não comeu, remove a cauda
        del cobra.coordenadas[-1]
        canvas.delete(cobra.quadrados[-1])
        del cobra.quadrados[-1]

    # Verifica colisões
    if verificar_colisao(cobra):
        fim_de_jogo()
    else:
        window.after(VELOCIDADE, proximo_turno, cobra, comida)

def mudar_direcao(nova_direcao):
    global direcao
    # Impede a cobra de voltar na direção oposta
    if nova_direcao == 'left' and direcao != 'right': direcao = nova_direcao
    elif nova_direcao == 'right' and direcao != 'left': direcao = nova_direcao
    elif nova_direcao == 'up' and direcao != 'down': direcao = nova_direcao
    elif nova_direcao == 'down' and direcao != 'up': direcao = nova_direcao

def verificar_colisao(cobra):
    x, y = cobra.coordenadas[0] # Posição da cabeça
    if x < 0 or x >= LARGURA_JOGO or y < 0 or y >= ALTURA_JOGO: return True
    for corpo_parte in cobra.coordenadas[1:]:
        if x == corpo_parte[0] and y == corpo_parte[1]: return True
    return False

def atualizar_placar():
    canvas.itemconfig(texto_placar, text="DATA POINTS: {}".format(score))

def fim_de_jogo():
    # Mantém o fundo, mas escurece
    canvas.create_rectangle(0, 0, LARGURA_JOGO, ALTURA_JOGO, fill="#000000", stipple="gray50", tag="overlay")
    
    canvas.create_text(LARGURA_JOGO/2, ALTURA_JOGO/2 - 30,
                       font=('Impact', 70), text="SYSTEM FAILURE", fill=COR_GAME_OVER, tag="gameover")
    canvas.create_text(LARGURA_JOGO/2, ALTURA_JOGO/2 + 50,
                       font=('Consolas', 24), text=f"FINAL SCORE: {score}", fill=COR_TEXTO_PLACAR, tag="gameover")

# --- Configuração da Janela Principal (Tkinter) ---
window = Tk()
window.title("SENAI 4.0 - Tactical Snake Simulation")
window.resizable(False, False)

score = 0
direcao = 'right' # Começa indo para a direita

# Fonte mais moderna (tenta usar Consolas se disponível, senão a padrão)
try:
    fonte_placar = tkFont.Font(family="Consolas", size=18, weight="bold")
    fonte_gameover = tkFont.Font(family="Impact", size=70)
except:
    fonte_placar = tkFont.Font(size=18, weight="bold")
    fonte_gameover = tkFont.Font(size=70)

# O placar agora é interno ao Canvas
canvas = Canvas(window, bg=COR_FUNDO_BASE, height=ALTURA_JOGO, width=LARGURA_JOGO, highlightthickness=0)
canvas.pack()

window.update() # Garante dimensões

# Centralizar janela
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x_c = int((screen_width/2) - (window_width/2))
y_c = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{x_c}+{y_c}")

# Inicializa elementos visuais de fundo
desenhar_grade()

# Placar interno estilizado (canto superior esquerdo)
canvas.create_rectangle(10, 10, 220, 50, fill=COR_GRADE_LINHA, outline=COR_TEXTO_PLACAR, width=1, tag="ui")
texto_placar = canvas.create_text(115, 30, font=fonte_placar, text="DATA POINTS: 0", fill=COR_TEXTO_PLACAR, tag="ui")

# --- Configuração de Controles (Setas e WASD) ---
window.bind('<Left>', lambda event: mudar_direcao('left'))
window.bind('<Right>', lambda event: mudar_direcao('right'))
window.bind('<Up>', lambda event: mudar_direcao('up'))
window.bind('<Down>', lambda event: mudar_direcao('down'))
window.bind('<a>', lambda event: mudar_direcao('left'))
window.bind('<d>', lambda event: mudar_direcao('right'))
window.bind('<w>', lambda event: mudar_direcao('up'))
window.bind('<s>', lambda event: mudar_direcao('down'))

# --- Iniciar Jogo ---
cobra = Cobra()
comida = Comida()
proximo_turno(cobra, comida)

window.mainloop()