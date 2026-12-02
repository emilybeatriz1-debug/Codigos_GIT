try:
    nome = input("Nome do estudante: ")
    nota = float(input("Nota: "))
    print(f"{nome}: {nota}")
except ValueError:
    print("Erro: Digite um valor numérico válido para a nota.")