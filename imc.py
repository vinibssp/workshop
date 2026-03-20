peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros (ex: 1.75): "))

# Cálculo do IMC utilizando a fórmula:
# IMC = peso / altura²
imc = peso / (altura ** 2)

print(f"Seu IMC é: {imc:.22f}")

if imc < 18.5:
    print("Classificação: Abaixo do peso")
elif 18.5 <= imc <= 24.9:
    print("Classificação: Peso normal")
else:
    print("Classificação: Acima do peso")

