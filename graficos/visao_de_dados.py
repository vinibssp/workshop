import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Passo 1: Construindo base de dados (CSV)...")

np.random.seed(42)
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
cursos = ['Python', 'Robótica', 'Mecatrônica', 'IoT']

dados = []
for mes in meses:
    for curso in cursos:
        matriculas = np.random.randint(20, 100)
        satisfacao = round(np.random.uniform(7.0, 10.0), 1)
        dados.append([mes, curso, matriculas, satisfacao])

df = pd.DataFrame(dados, columns=['Mes', 'Curso', 'Matriculas', 'Satisfacao'])

arquivo_csv = 'dados_cursos_senai.csv'
df.to_csv(arquivo_csv, index=False)
print(f"Sucesso! Arquivo '{arquivo_csv}' salvo no computador.")

print("\nPrévia dos Dados Gerados:")
print(df.head())

print("\nPasso 2: Gerando visualização gráfica...")

sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

grafico = sns.barplot(
    data=df, 
    x='Mes', 
    y='Matriculas', 
    hue='Curso', 
    palette='viridis' 
)

plt.title('Evolução de Matrículas por Curso - SENAI Catalão (2026)', fontsize=16, fontweight='bold')
plt.xlabel('Mês do Semestre', fontsize=12)
plt.ylabel('Número de Alunos Inscritos', fontsize=12)
plt.legend(title='Treinamentos')

plt.tight_layout()

plt.show()