nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

print(f"Sua média foi: {media}")

if media >= 7:
    print("Status: Aprovado! Nos vemos no sábado.")
elif media >= 5:
    print("Status: Você está de Recuperação.")
else:
    print("Status: Reprovado.")
