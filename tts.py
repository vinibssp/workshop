from gtts import gTTS
import os

texto_para_falar = "Olá alunos do SENAI Catalão. Sejam bem vindos ao futuro da programação com Python."

voz = gTTS(text=texto_para_falar, lang='pt', slow=False)
voz.save("boas_vindas.mp3")

print("Arquivo de áudio 'boas_vindas.mp3' gerado com sucesso.")
print("No curso de sábado, aprenderemos a integrar isso em aplicativos reais.")

from IPython.display import Audio
Audio("boas_vindas.mp3")
