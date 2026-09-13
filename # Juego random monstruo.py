# Juego random monstruo 
import random

print(" BATALLA DEL CONOCIMIENTO ")

nombre = input("Ingresa tu nombre: ")

vidas = 3
correctas = 0

for i in range(1, 10):

    print("\nPregunta", i)

    if i == 1:
        respuesta = input("¿Cuánto es 20% de 150?\nA. 20\nB. 30\nC. 40\n")
        correcta = "B"

    elif i == 2:
        respuesta = input("¿Cuánto es 12 x 8?\nA. 96\nB. 86\nC. 76\n")
        correcta = "A"

    elif i == 3:
        respuesta = input("¿Cuánto es 50 + 25?\nA. 70\nB. 75\nC. 80\n")
        correcta = "B"

    elif i == 4:
        respuesta = input("Tengo ciudades pero no casas. ¿Qué soy?\nA. Mapa\nB. Libro\nC. Carro\n")
        correcta = "A"

    elif i == 5:
        respuesta = input("Cuanto más quitas, más grande se vuelve.\nA. Caja\nB. Agujero\nC. Mesa\n")
        correcta = "B"

    elif i == 6:
        respuesta = input("Tengo agujas pero no coso.\nA. Reloj\nB. Calculadora\nC. Celular\n")
        correcta = "A"

    elif i == 7:
        respuesta = input("¿Qué ayuda a reducir la contaminación?\nA. Reciclar\nB. Quemar basura\nC. Botarla al río\n")
        correcta = "A"

    elif i == 8:
        respuesta = input("La deforestación provoca:\nA. Más bosques\nB. Pérdida de hábitats\nC. Más animales\n")
        correcta = "B"

    else:
        respuesta = input("¿Cómo ahorrar agua?\nA. Dejar la llave abierta\nB. Reparar fugas\nC. Bañarse 1 hora\n")
        correcta = "B"

    if respuesta.upper() == correcta:
        print("✅ Correcto. Atacaste al monstruo.")
        correctas += 1
    else:
        print("❌ Incorrecto. Perdiste una vida.")
        vidas -= 1

    print(" Vidas:", vidas)

    if vidas == 0:
        break

print("\n===== RESULTADO FINAL =====")
print("Jugador:", nombre)
print("Respuestas correctas:", correctas)

if correctas >= 7 and vidas > 0:
    print(" ¡Ganaste! Derrotaste al monstruo.")
else:
    print(" El monstruo ganó la batalla.")