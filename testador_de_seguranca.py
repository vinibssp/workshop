import time

def testar_senha():
    print("--- TESTE DE SEGURANÇA PYTHON ---")
    senha = input("Digite uma senha comum (não use sua senha real): ")
    
    tem_maiuscula = any(char.isupper() for char in senha)
    tem_numero = any(char.isdigit() for char in senha)
    tamanho = len(senha)
    
    if tamanho < 6:
        print("Resultado: Essa senha seria quebrada em MILISSEGUNDOS.")
    elif tamanho >= 8 and tem_maiuscula and tem_numero:
        print("Resultado: Esta é uma senha forte. Levaria ANOS para ser quebrada.")
    else:
        print("Resultado: Senha média. Um computador comum levaria algumas HORAS.")

testar_senha()
