import matplotlib.pyplot as plt

# Simulando dados que um aluno do curso de sábado saberia manipular
categorias = ['Aluguel', 'Lazer', 'Comida', 'Internet', 'Economia']
valores = [1200, 450, 800, 150, 500]
cores = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0']

plt.figure(figsize=(8, 6))
plt.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=140, colors=cores)
plt.title('Análise Mensal de Gastos - Visão Profissional')
plt.show()

print("No curso de sábado, aprenderemos a gerar esses relatórios automaticamente de planilhas Excel.")
