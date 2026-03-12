nombre1 = input("como se llama el primer jugador: ")
nombre2 = input("como se llama el segundo jugador: ")

puntos1 = 0
puntos2 = 0

print("el mejor de 3 gana")

while puntos1 < 2 and puntos2 < 2:
    print("puntos de " + nombre1 + ": " + str(puntos1) + " puntos de " + nombre2 + ": " + str(puntos2))
    jugador1 = input("Hola " + nombre1 + "! Que eliges? PIEDRA, papel o tijeras: ")
    jugador2 = input("Hola " + nombre2 + "! Que eliges? PIEDRA, papel o tijeras: ")

    if jugador1 == jugador2: 
        print("empate")
    elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
        print(nombre1 + " gana")
        puntos1 += 1
    else:
        print(nombre2 + " gana")
        puntos2 += 1