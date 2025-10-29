import random

# Números aleatorios
print("Entero entre 1 y 10:", random.randint(1, 10))
print("Decimal entre 0 y 1:", random.random())

# Listas
colores = ["rojo", "verde", "azul"]
print("Color aleatorio:", random.choice(colores))
random.shuffle(colores)
print("Lista mezclada:", colores)