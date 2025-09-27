from random import *

Choose_flag = True

while Choose_flag:
    jugador = input("¡Es tu turno!, Escge entre: Piedra 🪨, Papel 📄, Lagarto 🦎, Spock 🖖 o Tijera ✂️  ").lower().strip()

    if jugador == "piedra" or jugador == "🪨" :
        print("¡Escogiste Piedra 🪨 !")
        eleccion = "🪨"
        Choose_flag = False

    elif jugador in ["papel", "📄"]:
        print("!Escogiste Papel 📄 !")
        eleccion = "📄"
        Choose_flag = False

    elif jugador in ["lagarto", "🦎"]:
        print("¡Escogiste Lagarto 🦎 !")
        eleccion = "🦎"
        Choose_flag = False

    elif jugador in ["spock", "🖖"]:
        print("¡Escogiste Spock 🖖 !")
        eleccion = "🖖"
        Choose_flag = False

    elif jugador in ["tijera", "✂️"]:
        print("¡Escogiste Tijera ✂️ !")
        eleccion = "✂️"
        Choose_flag = False
    
    else:
        print("Error, Opción No Válida")

eleccion_pc = choice(["🪨", "📄", "🦎", "🖖", "✂️"])

print(f"Combate: {eleccion } 🆚 {eleccion_pc}")

if eleccion_pc == eleccion:
    print("Empate 😐")

elif eleccion_pc == "🪨" and eleccion == "✂️":
    print("Ganó el PC 😓")
elif eleccion_pc == "🪨" and eleccion == "📄":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "🪨" and eleccion == "🦎":
    print("Ganó el PC 😓")
elif eleccion_pc == "🪨" and eleccion == "🖖":
    print("¡Ganaste! 🥳")

elif eleccion_pc == "📄" and eleccion == "✂️":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "📄" and eleccion == "🪨":
    print("Ganó el PC 😓")
elif eleccion_pc == "📄" and eleccion == "🦎":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "📄" and eleccion == "🖖":
    print("Ganó el PC 😓")

elif eleccion_pc == "✂️" and eleccion == "📄":
    print("Ganó el PC 😓")
elif eleccion_pc == "✂️" and eleccion == "🪨":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "✂️" and eleccion == "🦎":
    print("Ganó el PC 😓")
elif eleccion_pc == "✂️" and eleccion == "🖖":
    print("¡Ganaste! 🥳")

elif eleccion_pc == "🦎" and eleccion == "📄":
    print("Ganó el PC 😓")
elif eleccion_pc == "🦎" and eleccion == "🪨":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "🦎" and eleccion == "✂️":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "🦎" and eleccion == "🖖":
    print("Ganó el PC 😓")

elif eleccion_pc == "🖖" and eleccion == "📄":
    print("Ganaste! 🥳")
elif eleccion_pc == "🖖" and eleccion == "🪨":
    print("Ganó el PC 😓")
elif eleccion_pc == "🖖" and eleccion == "🦎":
    print("¡Ganaste! 🥳")
elif eleccion_pc == "🖖" and eleccion == "✂️":
    print("Ganó el PC 😓")