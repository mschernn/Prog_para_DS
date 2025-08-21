## Algoritmo da amizade

def ligar_amigo():
    atendeu = False
    
    while not atendeu:
        print("Ligando para o amigo...")
        resposta = input("O amigo atendeu? (s/n): ").lower()
        
        if resposta == 'n':
            print("Amigo não atendeu. Tentando novamente...")
            continue

        if resposta == 's':
            atendeu = True
            print("Amigo atendeu!")
     
        resposta = input("Vamos comer algo juntos? (s/n): ").lower()
        if resposta == 's':
            print("Amigo novo na área!")

        if resposta == 'n':
            resposta = input("Talvez tenha tempo para uma bebida? (s/n): ").lower()
            if resposta == 's':
                bebida = input("Escolha uma bebida: 1.Café, 2.Chá, 3.Chocolate: ")
                cardapio_beb = {
                    '1': 'Café',
                    '2': 'Chá',
                    '3': 'Chocolate'}        
                print(f"Bebida escolhida: {cardapio_beb[bebida]}")
                if resposta == 's':
                    print("Amigo novo na área!")

            elif resposta == 'n':
                n = 3
                for i in range(n):
                    interesse = input(f"Você tem interesse em algo? (s/n) ({i+1}/{n}): ").lower()

                



'''
        if resposta == 's':
            print("Amigo novo na área!")
            return
'''
# Executar o programa
print("Iniciando algoritmo da amizade")
resultado_ligacao = ligar_amigo()