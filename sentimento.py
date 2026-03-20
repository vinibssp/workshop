from textblob import TextBlob
from deep_translator import GoogleTranslator

def analisar_clima(texto):
    try:
        # Traduzindo do português para o inglês
        texto_en = GoogleTranslator(source='pt', target='en').translate(texto)
        
        # Analisando o sentimento com TextBlob
        blob = TextBlob(texto_en)
        polaridade = blob.sentiment.polarity
        
        if polaridade > 0.1:
            return "Resultado: Positivo"
        elif polaridade < -0.1:
            return "Resultado: Negativo"
        else:
            return "Resultado: Neutro"
    except Exception as e:
        return f"Houve um problema na tradução: {e}"

# Teste prático
frases = [
    "O curso de sábado no SENAI vai ser excelente",
    "Estou preocupado com o prazo do projeto",
    "Hoje é apenas mais um dia comum"
]

print("Análise de Sentimentos em Tempo Real")
for f in frases:
    print(f"Texto: '{f}' -> {analisar_clima(f)}")
