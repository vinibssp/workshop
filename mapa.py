import folium
import webbrowser # Para abrir o navegador automaticamente
import os

# Coordenadas aproximadas de Catalão
catalao_coords = [-18.1667, -47.9444]
mapa = folium.Map(location=catalao_coords, zoom_start=14)

# Adicionando pontos de interesse
pontos = [
    {"loc": [-18.171, -47.940], "pop": "Cliente A (Premium)"},
    {"loc": [-18.160, -47.950], "pop": "Cliente B (Padrão)"},
    {"loc": [-18.152907308753907, -47.9293928952113], "pop": "SENAI Catalão (Base)"}
]

for p in pontos:
    folium.Marker(p["loc"], popup=p["pop"]).add_to(mapa)

# 1. Salva o mapa como um arquivo HTML
nome_arquivo = "mapa_interativo.html"
mapa.save(nome_arquivo)

print(f"Mapa gerado com sucesso em: {nome_arquivo}")

# 2. Abre o arquivo automaticamente no seu navegador padrão
webbrowser.open('file://' + os.path.realpath(nome_arquivo))