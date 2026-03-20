# No Colab, primeiro rodamos: !pip install googletrans==4.0.0-rc1
from googletrans import Translator

translator = Translator()
texto_orig = "Python ist eine wunderbare Programmiersprache." # Alemão
print(f"Original: {texto_orig}")

traducao = translator.translate(texto_orig, src='de', dest='pt')
print(f"Traduzido: {traducao.text}")
