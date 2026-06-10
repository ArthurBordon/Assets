import time

# Pausa o programa por 3 segundos             
pausa = str
print("Iniciando o Jogo...")
# Pausa o programa por 3 segundos        
time.sleep(2) 
pausa = input("Pressione ENTER para continuar... ")

print('=========MENU=========')
print('1- Jogar')
print('2- Sair')
print("======================")
opcao = int(input("Escolha uma opcão "))

match opcao:
    case 1:
        print("Carregando...")
        time.sleep(2)
    case 2:
        print("Saindo...")
        time.sleep(2)
        StopIteration
    case _:
        print("Opção inválida! ")
        StopIteration
print("Você partiu em uma missão, em busca de\nencontrar o lorde Farquaad e expulgar sua existência!")
time.sleep(4)
print("Após horas vagando sem rumo, você encontrou\nequipamentos largados em uma tenda velha\n Você pode escolher entre")
time.sleep(3)
equipamento_incial = int(input("1 - Cajado\n2 - Espada\n3 - Martelo\n "))
cajado = 1
espada = 2
martelo = 3