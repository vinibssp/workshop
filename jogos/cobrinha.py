from tkinter import *
import random
from tkinter import font as tkFont

LARGURA_JOGO = 640  
ALTURA_JOGO = 640
VELOCIDADE = 90     
ESPACO_TAMANHO = 20
PARTES_CORPO = 4    


COR_FUNDO_BASE = "#051A2B"   
COR_GRADE_LINHA = "#0D3150" 
COR_COBRA_CABECA = "#FF4500" 
COR_COBRA_CORPO = "#ED1C24"  
COR_COMIDA = "#00F2FE"       
COR_TEXTO_PLACAR = "#FFFFFF" 
COR_GAME_OVER = "#FFD700"    

class Cobra:
    def __init__(self):
        self.tamanho_corpo = PARTES_CORPO
        self.coordenadas = []
        self.quadrados = []

        start_x = (LARGURA_JOGO // (2 * ESPACO_TAMANHO)) * ESPACO_TAMANHO
        start_y = (ALTURA_JOGO // (2 * ESPACO_TAMANHO)) * ESPACO_TAMANHO

        for i in range(0, PARTES_CORPO):
            self.coordenadas.append([start_x, start_y])

        for i, (x, y) in enumerate(self.coordenadas):
            cor = COR_COBRA_CABECA if i == 0 else COR_COBRA_CORPO
            
            quadrado = canvas.create_oval(x + 2, y + 2, x + ESPACO_TAMANHO - 2, 
                                        y + ESPACO_TAMANHO - 2, fill=cor, 
                                        outline="#000000", width=1, tag="cobra")
            self.quadrados.append(quadrado)

class Comida:
    def __init__(self):
        self.nova_posicao()

    def nova_posicao(self):
        x = random.randint(2, (LARGURA_JOGO // ESPACO_TAMANHO) - 3) * ESPACO_TAMANHO
        y = random.randint(4, (ALTURA_JOGO // ESPACO_TAMANHO) - 3) * ESPACO_TAMANHO
        self.coordenadas = [x, y]
        
        canvas.delete("comida")
        canvas.create_oval(x + 3, y + 3, x + ESPACO_TAMANHO - 3, 
                           y + ESPACO_TAMANHO - 3, fill=COR_COMIDA, 
                           outline="#FFFFFF", width=2, tag="comida")

def desenhar_grade():
    for x in range(0, LARGURA_JOGO, ESPACO_TAMANHO):
        canvas.create_line(x, 0, x, ALTURA_JOGO, fill=COR_GRADE_LINHA, width=1, tag="grade")
    for y in range(0, ALTURA_JOGO, ESPACO_TAMANHO):
        canvas.create_line(0, y, LARGURA_JOGO, y, fill=COR_GRADE_LINHA, width=1, tag="grade")

def proximo_turno(cobra, comida):
    x, y = cobra.coordenadas[0]

    if direcao == "up": y -= ESPACO_TAMANHO
    elif direcao == "down": y += ESPACO_TAMANHO
    elif direcao == "left": x -= ESPACO_TAMANHO
    elif direcao == "right": x += ESPACO_TAMANHO

    cobra.coordenadas.insert(0, (x, y))
    
    quadrado = canvas.create_oval(x + 2, y + 2, x + ESPACO_TAMANHO - 2, 
                                 y + ESPACO_TAMANHO - 2, fill=COR_COBRA_CABECA, 
                                 outline="#000000", width=1)
    cobra.quadrados.insert(0, quadrado)

    if len(cobra.quadrados) > 1:
        canvas.itemconfig(cobra.quadrados[1], fill=COR_COBRA_CORPO)

    if x == comida.coordenadas[0] and y == comida.coordenadas[1]:
        global score
        score += 1
        atualizar_placar()
        comida.nova_posicao()
    else:
        del cobra.coordenadas[-1]
        canvas.delete(cobra.quadrados[-1])
        del cobra.quadrados[-1]

    if verificar_colisao(cobra):
        fim_de_jogo()
    else:
        window.after(VELOCIDADE, proximo_turno, cobra, comida)

def mudar_direcao(nova_direcao):
    global direcao
    if nova_direcao == 'left' and direcao != 'right': direcao = nova_direcao
    elif nova_direcao == 'right' and direcao != 'left': direcao = nova_direcao
    elif nova_direcao == 'up' and direcao != 'down': direcao = nova_direcao
    elif nova_direcao == 'down' and direcao != 'up': direcao = nova_direcao

def verificar_colisao(cobra):
    x, y = cobra.coordenadas[0]
    if x < 0 or x >= LARGURA_JOGO or y < 0 or y >= ALTURA_JOGO: return True
    for corpo_parte in cobra.coordenadas[1:]:
        if x == corpo_parte[0] and y == corpo_parte[1]: return True
    return False

def atualizar_placar():
    canvas.itemconfig(texto_placar, text="DATA POINTS: {}".format(score))

def fim_de_jogo():
    canvas.create_rectangle(0, 0, LARGURA_JOGO, ALTURA_JOGO, fill="#000000", stipple="gray50", tag="overlay")
    
    canvas.create_text(LARGURA_JOGO/2, ALTURA_JOGO/2 - 30,
                       font=('Impact', 70), text="SYSTEM FAILURE", fill=COR_GAME_OVER, tag="gameover")
    canvas.create_text(LARGURA_JOGO/2, ALTURA_JOGO/2 + 50,
                       font=('Consolas', 24), text=f"FINAL SCORE: {score}", fill=COR_TEXTO_PLACAR, tag="gameover")

window = Tk()
window.title("SENAI 4.0 - Tactical Snake Simulation")
window.resizable(False, False)

score = 0
direcao = 'right'

try:
    fonte_placar = tkFont.Font(family="Consolas", size=18, weight="bold")
    fonte_gameover = tkFont.Font(family="Impact", size=70)
except:
    fonte_placar = tkFont.Font(size=18, weight="bold")
    fonte_gameover = tkFont.Font(size=70)

canvas = Canvas(window, bg=COR_FUNDO_BASE, height=ALTURA_JOGO, width=LARGURA_JOGO, highlightthickness=0)
canvas.pack()

window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x_c = int((screen_width/2) - (window_width/2))
y_c = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{x_c}+{y_c}")

desenhar_grade()

canvas.create_rectangle(10, 10, 220, 50, fill=COR_GRADE_LINHA, outline=COR_TEXTO_PLACAR, width=1, tag="ui")
texto_placar = canvas.create_text(115, 30, font=fonte_placar, text="DATA POINTS: 0", fill=COR_TEXTO_PLACAR, tag="ui")

window.bind('<Left>', lambda event: mudar_direcao('left'))
window.bind('<Right>', lambda event: mudar_direcao('right'))
window.bind('<Up>', lambda event: mudar_direcao('up'))
window.bind('<Down>', lambda event: mudar_direcao('down'))
window.bind('<a>', lambda event: mudar_direcao('left'))
window.bind('<d>', lambda event: mudar_direcao('right'))
window.bind('<w>', lambda event: mudar_direcao('up'))
window.bind('<s>', lambda event: mudar_direcao('down'))

cobra = Cobra()
comida = Comida()
proximo_turno(cobra, comida)

window.mainloop()