import cv2
import mediapipe as mp
import time
import os
import requests
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# --- CONFIGURAÇÃO DO MODELO ---
MODEL_FILE = "hand_landmarker.task"

if not os.path.exists(MODEL_FILE):
    print("Baixando inteligência para reconhecimento de mãos...")
    url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
    response = requests.get(url)
    with open(MODEL_FILE, "wb") as f:
        f.write(response.content)

# Inicializa o detector com a nova API de 2026
base_options = python.BaseOptions(model_asset_path=MODEL_FILE)
options = vision.HandLandmarkerOptions(base_options=base_options, num_hands=1)
detector = vision.HandLandmarker.create_from_options(options)

# --- FUNÇÕES DE FILTRO ---
def filtro_artista(img):
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inv = 255 - cinza
    blur = cv2.GaussianBlur(inv, (21, 21), 0)
    res = cv2.divide(cinza, 255 - blur, scale=256.0)
    return cv2.cvtColor(res, cv2.COLOR_GRAY2BGR)

def filtro_digital(img):
    return cv2.bitwise_not(img)

# --- CONTROLE DE ESTADO ---
cap = cv2.VideoCapture(0)
modo_atual = "NORMAL"
tempo_inicio_filtro_b = 0
mao_levantada_anteriormente = False

print("Sistema ativo! Pressione 'q' para sair.")

while cap.isOpened(): # CORREÇÃO AQUI: isOpened() em vez de is_opened()
    sucesso, frame = cap.read()
    if not sucesso:
        break

    frame = cv2.flip(frame, 1)
    
    # Prepara a imagem para o MediaPipe
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    resultado = detector.detect(mp_image)
    
    mao_no_ar = False
    
    if resultado.hand_landmarks:
        landmarks = resultado.hand_landmarks[0]
        y_pulso = landmarks[0].y
        y_dedo_medio = landmarks[12].y
        
        # Se o dedo médio estiver significativamente acima do pulso
        if y_dedo_medio < y_pulso - 0.1:
            mao_no_ar = True

    tempo_agora = time.time()

    # Lógica de Transição de Filtros
    if mao_no_ar:
        modo_atual = "ARTISTA"
        mao_levantada_anteriormente = True
    elif mao_levantada_anteriormente and not mao_no_ar:
        # Momento em que a mão abaixa: inicia o contador de 10s
        modo_atual = "DIGITAL"
        tempo_inicio_filtro_b = tempo_agora
        mao_levantada_anteriormente = False
    
    # Verifica se o tempo do Filtro B expirou
    if modo_atual == "DIGITAL":
        if (tempo_agora - tempo_inicio_filtro_b) >= 5:
            modo_atual = "NORMAL"

    # --- APLICAÇÃO VISUAL ---
    exibicao = frame.copy()
    legenda = "ESTADO: NORMAL"
    cor_txt = (0, 255, 0) # Verde

    if modo_atual == "ARTISTA":
        exibicao = filtro_artista(frame)
        legenda = "MODO: ARTISTA (MAO DETECTADA)"
        cor_txt = (0, 0, 0)
    elif modo_atual == "DIGITAL":
        exibicao = filtro_digital(frame)
        restante = int(5 - (tempo_agora - tempo_inicio_filtro_b))
        legenda = f"MODO: DIGITAL (RESET EM {restante}s)"
        cor_txt = (255, 255, 255)

    # Barra de Status Superior
    cv2.rectangle(exibicao, (0, 0), (frame.shape[1], 50), (40, 40, 40), -1)
    cv2.putText(exibicao, legenda, (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, cor_txt, 2)

    cv2.imshow('SENAI Catalao - Experiencia Interativa', exibicao)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
