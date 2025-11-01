numero = int(input('digite um numero '))

for i in range(1, numero+1, 1):
    if i % 2 != 0:  # se o resto da divisão por 2 for diferente de zero
        print(f"{i} é ímpar")
    else:
        print(f"{i} é par")


frutas = ["maçã", "banana", "uva", "goiaba"]

for fruta in frutas:
    print("Eu gosto de", fruta)


senha = "1234"
entrada = ""

while entrada != senha:
    entrada = input("Digite a senha: ")

print("Acesso liberado!")


opcao = ""

while opcao != "3":
    print("\nMENU")
    print("1 - Dizer Olá")
    print("2 - Dizer Tchau")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\nOlá! 👋")
    elif opcao == "2":
        print("\nTchau! 👋")
    elif opcao != "3":
        print("\nOpção inválida!")

print("\nPrograma finalizado!")
