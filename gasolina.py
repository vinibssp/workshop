preco_alcool = float(input("Preço do litro do Álcool: R$ "))
preco_gasolina = float(input("Preço do litro da Gasolina: R$ "))

# Regra dos 70%
limite = preco_gasolina * 0.7

if preco_alcool <= limite:
    print("Resultado: Abasteça com ÁLCOOL")
else:
    print("Resultado: Abasteça com GASOLINA")
