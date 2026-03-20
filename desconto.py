valor_produto = float(input("Qual o valor original do produto? R$ "))
porcentagem_desconto = float(input("Qual a porcentagem de desconto (0-100)? "))

# Calculando quanto será subtraído
valor_desconto = valor_produto * (porcentagem_desconto / 100)
valor_final = valor_produto - valor_desconto

print(f"O desconto será de: R$ {valor_desconto:.2f}")
print(f"O preço final com desconto é: R$ {valor_final:.2f}")
