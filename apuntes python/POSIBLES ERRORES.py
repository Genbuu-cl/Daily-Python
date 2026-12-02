# La función necesita playlist y nombre:
def buscar_cancion(playlist, nombre):
    ...

# Incorrecto: falta el argumento nombre.
buscar_cancion(playlist)

# Correcto: entregamos los dos argumentos.
buscar_cancion(playlist, nombre)
#---------------------------------------------------------------------------------
# Si necesitamos utilizar el índice, guardamos el resultado.
indice = buscar_cancion(playlist, nombre)

# Python comienza los índices en 0.
# Para mostrar una posición contando desde 1, sumamos uno.
print(indice + 1)

# input devuelve texto.
# int convierte el texto a entero si es posible.
minutos = int(input("Minutos: "))

if minutos < 2:
    print("Duración inválida")
    return  # No se ejecutan las instrucciones siguientes.
