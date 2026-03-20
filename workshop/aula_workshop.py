# Parte 1: Coleta de dados
print("Bem-vindo ao seu Assistente Financeiro Python")
nome = input("Como posso te chamar? ")
salario = float(input(f"{nome}, qual é o seu salário mensal? "))
objetivo = float(input("Quanto você deseja economizar por mês? "))

# Parte 2: Cálculo de porcentagem
porcentagem = (objetivo / salario) * 100

print(f"Para guardar R${objetivo}, você precisa poupar {porcentagem:.1f}% do seu salário.")

if porcentagem > 30:
    print("Cuidado! Esse objetivo pode ser muito agressivo para o seu orçamento.")
else:
    print("Este é um objetivo saudável. Vamos em frente!")


# Parte 3: Somando despesas
total_despesas = 0
continuar = "s"

print("\nVamos listar suas despesas principais.")

while continuar.lower() == "s":
    item = input("Nome da despesa: ")
    valor = float(input(f"Valor de {item}: "))
    total_despesas = total_despesas + valor
    
    continuar = input("Deseja adicionar outra despesa? (s/n): ")

saldo_final = salario - total_despesas

print(f"\nResumo para {nome}:")
print(f"Total gasto: R${total_despesas}")
print(f"Saldo restante: R${saldo_final}")

if saldo_final < objetivo:
    print("Alerta: Você não conseguirá atingir sua meta de economia com esses gastos!")
else:
    print("Parabéns! Você está dentro da meta.")
