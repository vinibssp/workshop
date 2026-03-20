import yfinance as yf

# Buscando dados de uma empresa (Ex: Petrobras ou Apple)
# PETR4.SA para Petrobras na Bolsa Brasileira
acao = yf.Ticker("PETR4.SA") #VALE3.SA   ITUB4.SA   AAPL
dados = acao.history(period="1d")
preco_atual = dados['Close'].iloc[-1]

print(f"O preço atual da PETR4 na bolsa hoje é: R$ {preco_atual:.2f}")
print("Imagine criar um robô que te avisa por e-mail quando uma ação chega no preço que você quer.")
