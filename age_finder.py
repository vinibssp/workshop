import cv2
import threading
from deepface import DeepFace

# Inicializa a captura da webcam
cap = cv2.VideoCapture(0)

# Variaveis globais para controlar o processamento paralelo
resultados = None
analisando = False
frame_atual = None

def processar_ia():
    """Funcao que roda em segundo plano para nao travar o video"""
    global resultados, analisando, frame_atual
    try:
        # Usa o frame_atual copiado da thread principal
        resultados = DeepFace.analyze(frame_atual, actions=['age', 'gender'], enforce_detection=False, align=True)
    except Exception:
        pass
    # Libera a flag para a proxima analise
    analisando = False

print("Iniciando a webcam... Pressione 'q' na janela do video para sair.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Erro ao capturar imagem da webcam.")
        break

    # Se a IA estiver livre, envia o frame atual para ser analisado em segundo plano
    if not analisando:
        frame_atual = frame.copy()
        analisando = True
        # Inicia a thread separada
        threading.Thread(target=processar_ia, daemon=True).start()

    # Se a IA ja retornou algum resultado anterior, desenha na tela continuamente
    if resultados:
        if isinstance(resultados, list):
            res = resultados[0]
        else:
            res = resultados

        # Aplica a compensacao de idade
        idade = max(1, int(res.get('age', 0)) - 5)
        
        # genero_dict = res.get('gender', {})
        # genero = "Mulher" if genero_dict.get('Woman', 0) > genero_dict.get('Man', 0) else "Homem"

        # Captura as probabilidades exatas do dicionario
        genero_dict = res.get('gender', {})
        prob_mulher = genero_dict.get('Woman', 0)
        prob_homem = genero_dict.get('Man', 0)

        # Define o texto mostrando a porcentagem de confianca da IA
        if prob_mulher > prob_homem:
            genero = f"Mulher ({prob_mulher:.0f}%)"
        else:
            genero = f"Homem ({prob_homem:.0f}%)"

        faixa_etaria = "Crianca"
        if idade >= 20:
            faixa_etaria = "Adulto"
        elif idade >= 13:
            faixa_etaria = "Adolescente"

        region = res.get('region', {})
        x = region.get('x', 0)
        y = region.get('y', 0)
        w = region.get('w', 0)
        h = region.get('h', 0)

        if w > 0 and h > 0:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            texto = f"{genero}, {idade} anos ({faixa_etaria})"
            cv2.putText(frame, texto, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow('Detector de Idade e Genero', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()