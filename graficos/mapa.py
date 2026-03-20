import folium
import webbrowser
import os

catalao_coords = [-18.1667, -47.9444]
mapa = folium.Map(location=catalao_coords, zoom_start=14)

pontos = [
    {"loc": [-18.171, -47.940], "pop": "Cliente A (Premium)"},
    {"loc": [-18.160, -47.950], "pop": "Cliente B (Padrão)"},
    {"loc": [-18.152907308753907, -47.9293928952113], "pop": "SENAI Catalão (Base)"}
]

for p in pontos:
    folium.Marker(p["loc"], popup=p["pop"]).add_to(mapa)

nome_arquivo = "mapa_interativo.html"
mapa.save(nome_arquivo)

print(f"Mapa gerado com sucesso em: {nome_arquivo}")

webbrowser.open('file://' + os.path.realpath(nome_arquivo))