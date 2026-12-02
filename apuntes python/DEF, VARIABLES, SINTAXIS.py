# Creamos una lista vacía donde guardaremos todas las canciones.
# La lista existe durante toda la ejecución del programa.
playlist = []
#---------------------------------

# Creamos un diccionario que representa una canción.
# Cada dato se guarda mediante una clave y su valor correspondiente.
cancion = {
    "nombre": "Neblina",    # Nombre de la canción (texto).
    "minutos": 3,           # Duración en minutos (entero).
    "descargas": 650,       # Cantidad de descargas (entero).
    "popular": False        # Estado inicial: todavía no se actualiza.
}

# Agregamos el diccionario al final de la lista playlist.
playlist.append(cancion)


def menu_playlist():
    # Esta función solamente muestra las opciones en pantalla.
    # No necesita recibir parámetros porque no utiliza datos externos.
    # Tampoco necesita return porque no debe devolver un resultado.

    print("========== MENÚ PRINCIPAL ==========")
    print("1. Mostrar canciones")
    print("2. Actualizar populares")
    print("3. Eliminar canción")
    print("4. Buscar canción")
    print("5. Agregar canción")
    print("6. Salir")
    print("====================================")

#Llama la funcion(en este caso el "()" va vacio porque no hay parametros dentro del menu_playlist)
menu_playlist()



def elegir_opcion():
    # Inicializamos opcion en 0 para que comience fuera del rango permitido.
    opcion = 0

    # Repetimos la pregunta mientras la opción sea menor que 1
    # o mayor que 6. Los valores válidos son del 1 al 6.
    while opcion < 1 or opcion > 6:

        try:
            # input() recibe texto; int() intenta convertirlo a entero.
            opcion = int(input("Seleccione una opción: "))

            # Si el número está fuera del rango, mostramos un mensaje.
            # Como sigue fuera del rango, el while volverá a preguntar.
            if opcion < 1 or opcion > 6:
                print("Opción inválida")

        except ValueError:
            # ValueError ocurre si no se puede convertir lo ingresado a entero,
            # por ejemplo, si el usuario escribe letras.
            print("Debe ingresar un número")

    # Cuando la opción está entre 1 y 6, devolvemos ese número.
    return opcion

opcion = elegir_opcion()
# Guardamos en la variable opcion el número que devuelve la función.




def actualizar_populares(playlist):
    # Recorremos todos los diccionarios que están dentro de la lista.
    for cancion in playlist:

        # Consultamos el valor asociado a la clave "descargas".
        if cancion["descargas"] > 500:

            # Si tiene más de 500 descargas, cambiamos popular a True.
            cancion["popular"] = True

        else:
            # Si tiene 500 o menos, su estado será False.
            cancion["popular"] = False
#------------------------------------------------------------------

def mostrar_canciones(playlist):

    # Antes de mostrar, actualizamos el estado de popularidad de las canciones.
    actualizar_populares(playlist)

    # len(playlist) cuenta cuántas canciones hay.
    # Si la cantidad es 0, la lista está vacía.
    if len(playlist) == 0:
        print("No hay canciones en la playlist")

    else:
        # Si hay canciones, recorremos cada diccionario de la lista.
        for cancion in playlist:
            print("--------------------------------------------")

            # Mostramos los valores accediendo a las claves del diccionario.
            print("Nombre:", cancion["nombre"])
            print("Duración (min):", cancion["minutos"])
            print("Descargas:", cancion["descargas"])

            # Consultamos el valor booleano de la clave "popular".
            if cancion["popular"]:
                print("ESTADO: Canción Popular")
            else:
                print("ESTADO: Canción Estándar")

            print("--------------------------------------------")
#---------------------------------------------------------------------------------


def buscar_cancion(playlist, nombre):

    # enumerate() permite recorrer la lista obteniendo dos datos:
    # index: posición del elemento, comenzando desde 0.
    # cancion: el diccionario que está en esa posición.
    for index, cancion in enumerate(playlist):

        # Comparamos el nombre buscado con el nombre guardado.
        # == compara los dos textos.
        if cancion["nombre"] == nombre:

            # Mostramos la posición para el usuario.
            # Sumamos 1 porque las personas suelen contar desde 1,
            # pero los índices de Python comienzan desde 0.
            print("Posición:", index + 1)

            # Devolvemos el índice real para que otra parte del programa lo use.
            return index

    # Si termina el for sin encontrar coincidencias, devolvemos -1.
    return -1
#---------------------------------------------------------------------------------

# Enviamos los dos argumentos que pide la función:
# la lista playlist y el nombre que queremos encontrar.
indice = buscar_cancion(playlist, "Neblina")

# Guardamos el resultado que devuelve la función en indice.
#---------------------------------------------------------------------------------

#---------------------------------------------------------------------------------
def eliminar_cancion(playlist):

    # Solicitamos el nombre de la canción que se desea eliminar.
    nombre = input("Ingrese el nombre de la canción que desea eliminar: ")

    # Llamamos a la función de búsqueda y guardamos el índice que devuelve.
    indice = buscar_cancion(playlist, nombre)

    # Si el resultado es distinto de -1, significa que se encontró.
    if indice != -1:

        # pop(indice) elimina de la lista el elemento de esa posición.
        playlist.pop(indice)

        # Confirmamos que se eliminó la canción.
        print("La canción", nombre, "fue borrada exitosamente")

    else:
        # Si buscar_cancion devolvió -1, no existe una coincidencia.
        print("La canción", nombre, "no se encuentra en tu playlist")

#---------------------------------------------------------------------------------

def validar_nombre(nombre):

    # strip() quita espacios al inicio y al final del texto.
    # Comprobamos que no quede vacío y que tenga al menos 2 caracteres.
    if nombre.strip() == "" or len(nombre.strip()) < 2:

        # False significa que el nombre no cumple las condiciones.
        return False

    # Si no entra al if, el nombre es válido.
    return True
#---------------------------------------------------------------------------------

#---------------------------------------------------------------------------------
def validar_minutos(minutos):

    # La duración debe ser un entero mayor o igual a 2.
    if minutos >= 2:
        return True

    # Si es menor que 2, no cumple la condición.
    return False
#---------------------------------------------------------------------------------


#---------------------------------------------------------------------------------
def validar_descargas(descargas):

    # La cantidad de descargas debe ser mayor que 0.
    if descargas > 0:
        return True

    # Si es 0 o un número negativo, el dato no es válido.
    return False
#---------------------------------------------------------------------------------

#---------------------------------------------------------------------------------
def agregar_cancion(playlist):

    # Solicitamos el nombre y quitamos espacios externos.
    nombre = input("Ingrese el nombre de la canción: ").strip()

    # Llamamos a la función que valida el nombre.
    # Si devuelve False, mostramos el error y terminamos esta función.
    if validar_nombre(nombre) == False:
        print("Error: nombre inválido")
        return

    try:
        # input() recibe texto e int() intenta convertirlo a entero.
        minutos = int(input("Ingrese la duración en minutos: "))

        # Comprobamos el número usando nuestra función de validación.
        if validar_minutos(minutos) == False:
            print("La duración debe ser de al menos 2 minutos")
            return

    except ValueError:
        # Si el usuario escribe letras o un valor no convertible a entero,
        # se ejecuta este bloque y no se agrega la canción.
        print("Debe ingresar un número entero para los minutos")
        return

    try:
        # Solicitamos las descargas y convertimos el dato a entero.
        descargas = int(input("Ingrese las descargas: "))

        # Comprobamos las descargas con su función de validación.
        if validar_descargas(descargas) == False:
            print("Las descargas deben ser mayores que 0")
            return

    except ValueError:
        # Evitamos que el programa se interrumpa si ingresan texto.
        print("Debe ingresar un número entero para las descargas")
        return

    # Llegamos aquí solamente si los tres datos son válidos.
    # Creamos el diccionario con la información de la canción.
    cancion = {
        "nombre": nombre,
        "minutos": minutos,
        "descargas": descargas,
        "popular": False  # Toda canción nueva comienza como no popular.
    }

    # Agregamos el nuevo diccionario al final de la lista.
    playlist.append(cancion)

    print("Canción agregada correctamente")
#---------------------------------------------------------------------------------