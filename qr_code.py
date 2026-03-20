# No Colab, primeiro rodamos: !pip install qrcode
import qrcode

# Link que você quer transformar em QR Code
dados = "https://www.google.com" # Pode ser o link de pré-inscrição do curso

# Gerando o código
img = qrcode.make(dados)

# Salvando e mostrando
img.save("qrcode_workshop.png")
print("QR Code gerado com sucesso em 3 segundos!")
img.show()
