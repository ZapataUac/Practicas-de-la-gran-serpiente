import random

def saludo():
    print ("Pierdra, papel o Tijera....")

while True:
   
    saludo()
    print ("1) Pierdra")
    print ("2) Papel")
    print ("3) Tijera")
    print ("4) No quiero jugar mas")

    jugador = int(input("¿Tu eliges? "))

    if jugador == 4: break

    if jugador == "": continue

    match int(jugador):
        case 1:
            print("Tu eleijiste piedra")
        case 2:
            print("Tu eleijiste papel")
        case 3:
            print("Tu eleijiste tijera")

    maquina = random.randint(1,3)

    match int(maquina):
        case 1:
            print("La maquina elijio piedra")
        case 2:
            print("La maquina elijio papel")
        case 3:
            print("La maquina elijio tijera")

    if jugador == maquina:
        print ("Empate")
    elif (jugador == 1 and maquina == 3) or (jugador == 3 and maquina == 2) or (jugador == 2 and maquina == 1):
        print ("Ganaste")
    else:
        print ("Perdiste")

    input()






    
