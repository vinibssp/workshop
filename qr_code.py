import qrcode

dados = "https://www.google.com"

img = qrcode.make(dados)

img.save("qrcode_workshop.png")
print("QR Code gerado com sucesso em 3 segundos!")
img.show()
