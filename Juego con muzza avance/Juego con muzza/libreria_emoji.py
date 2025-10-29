# Importamos la librería emojis para mostrar emojiss
import emoji

# Mostramos emojiss directamente
print(emoji.emojize("Hola mundo! :globe_showing_Americas:"))
print(emoji.emojize("Python es divertido :snake:"))


# Almacenamos emojiss en variables
corazon = emoji.emojize(":red_heart:")
mano_ok = emoji.emojize(":OK_hand:")

print("\nMis emojiss favoritos:")
print(f"Corazón: {corazon}")
print(f"Mano OK: {mano_ok}")

# Combinamos texto con emojiss
mensaje = emoji.emojize(f"\nMe encanta programar en Python {corazon}")

# print(emoji.EMOJI_DATA)  # Mostrará todos los emojis con sus códigosprint(banderas)
#print(emoji.EMOJI_DATA)

peliculas=[
        ("El Rey León", emoji.emojize(":lion:"), emoji.emojize(":crown:"),  emoji.emojize(":sun:")),
        ("El Robo Del Siglo", emoji.emojize(":bank:"), emoji.emojize(":performing_arts:"),  emoji.emojize(":money_bag:")),
        ("Wall-E", emoji.emojize(":robot:"), emoji.emojize(":wastebasket:"),  emoji.emojize(":milky_way:")),
        ("Titanic", emoji.emojize(":ship:"), emoji.emojize(":ice:") ,  emoji.emojize(":broken_heart:")),
        ("Volver Al Futuro", emoji.emojize(":automobile:"), emoji.emojize(":zap:",language="alias"),  emoji.emojize(":alarm_clock:")),
        ("UP", emoji.emojize(":house:"), emoji.emojize(":balloon:"),  emoji.emojize(":old_man:")),
        ("Avatar", emoji.emojize(":earth_americas:",language="alias"), emoji.emojize(":blue_circle:"), emoji.emojize(":evergreen_tree:")),
        ("Madagascar", emoji.emojize(":lion:"), emoji.emojize(":zebra:"), emoji.emojize(":palm_tree:")),
        ("Joker", emoji.emojize(":clown_face:"), emoji.emojize(":joker:"), emoji.emojize(":broken_heart:")),
        ("Rápidos y Furiosos", emoji.emojize(":checkered_flag:",language="alias"), emoji.emojize(":racing_car:"), emoji.emojize(":dash:",language="alias")),
]

print (peliculas)