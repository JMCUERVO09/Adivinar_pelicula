import random
import emoji

#Funcion registro
def registrarse (nombre, apellido, inicial):
    usuario=(f"{inicial.lower()}{apellido.lower()}@pioix.edu.ar")
    print(f"Tu usuario institucional va a ser: {usuario}")

#Funcion inicar sesion
def iniciar_sesion(nombre,apellido, inicial):
    usuario=(f"{inicial.lower()}{apellido.lower()}@pioix.edu.ar")
    intentos = 0
    while intentos < 3:
        rta=input("Ingrese su usuario institucional:")
        if rta==usuario:
                return True
        else:
            print ("Usuario incorrecto")
            intentos=intentos+ 1 
            print(f"Intentos: {intentos}/3")
    return False

# Juego de adivinar películas
def jugar():
    peliculas=[
            ("El Rey León", emoji.emojize(":lion:"), emoji.emojize(":crown:"),  emoji.emojize(":sun:"), "3 palabras"),
            ("El Robo Del Siglo", emoji.emojize(":bank:"), emoji.emojize(":performing_arts:"),  emoji.emojize(":money_bag:"), "4 palabras"),
            ("Wall-E", emoji.emojize(":robot:"), emoji.emojize(":wastebasket:"),  emoji.emojize(":milky_way:"), "1 palabra"),
            ("Titanic", emoji.emojize(":ship:"), emoji.emojize(":ice:") ,  emoji.emojize(":broken_heart:"), "1 palabra"),
            ("Volver Al Futuro", emoji.emojize(":automobile:"), emoji.emojize(":zap:",language="alias"),  emoji.emojize(":alarm_clock:"), "3 palabras"),
            ("UP", emoji.emojize(":house:"), emoji.emojize(":balloon:"),  emoji.emojize(":old_man:"), "1 palabra"),
            ("Avatar", emoji.emojize(":earth_americas:",language="alias"), emoji.emojize(":blue_circle:"), emoji.emojize(":evergreen_tree:"), "1 palabra"),
            ("Madagascar", emoji.emojize(":lion:"), emoji.emojize(":zebra:"), emoji.emojize(":palm_tree:"), "1 palabra"),
            ("Joker", emoji.emojize(":clown_face:"), emoji.emojize(":joker:"), emoji.emojize(":broken_heart:"), "1 palabra"),
            ("Rápidos y Furiosos", emoji.emojize(":checkered_flag:",language="alias"), emoji.emojize(":racing_car:"), emoji.emojize(":dash:",language="alias"), "3 palabras"),
    ]
    random.shuffle(peliculas)
    puntos = 0
    print("Elegí la dificultad del juego:")
    print("1. Fácil (con pista de cuántas palabras tiene el título)")
    print("2. Difícil (solo los emojis)")
    modo = int(input("Elegí 1 o 2: "))
    print("¡Comienza el juego de adivinar películas!")
    print("¡RECUERDA PONER LAS TILDES!")
    if modo==2:
        for peli in peliculas:
            titulo = peli[0]
            emojis = (peli[1],peli[2],peli[3])
            print(f"Película: {' '.join(emojis)}")
            respuesta = input("Tu respuesta: ")
            if respuesta.lower().strip() == titulo.lower():
                print(emoji.emojize(":white_check_mark:",language="alias"),"¡Correcto!")
                puntos += 1
            else:
                print( emoji.emojize(":x:",language="alias"),f"Incorrecto. Era: {titulo}")
    else:
        for peli in peliculas:
            titulo = peli[0]
            emojis = (peli[1],peli[2],peli[3])
            pista= peli[4]
            print(f"Película: {' '.join(emojis)}",{pista})
            respuesta = input("Tu respuesta: ")
            if respuesta.lower().strip() == titulo.lower():
                print(emoji.emojize(":white_check_mark:",language="alias"),"¡Correcto!")
                puntos += 1
            else:
                print( emoji.emojize(":x:",language="alias"),f"Incorrecto. Era: {titulo}")
    print(f" Fin del juego. Tu puntaje: {puntos} de {len(peliculas)}")

# Código del juego

nombre=(input("Ingresa tu nombre:"))
apellido=(input("Ingresa tu apellido:"))
inicial=nombre[0]
print("===== MENÚ PRINCIPAL =====")
print("1. Registrarse")
print("2. Iniciar sesión y jugar")
print("3. Salir")
ele = int(input("Elige una opción (1-3): "))
if ele==1:
    registrarse(nombre,apellido,inicial)
    jugar()
elif ele == 2:
    if iniciar_sesion(nombre, apellido, inicial):
        print("Iniciaste sesión correctamente.")
        jugar()
    else:
        print("No se pudo iniciar sesión. Fin del programa.")

elif ele ==3:
    print("¡Hasta luego, gracias por confiar en nosotros!")
else:
    print("ERROR: opcion no válida, solo hay 3 opciones")