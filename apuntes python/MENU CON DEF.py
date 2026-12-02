# Inicializamos opcion en 0 para poder entrar al while.
opcion = 0

# El menú se repetirá mientras la opción sea distinta de 6.
while opcion != 6:

    # Mostramos las seis opciones.
    menu_playlist()

    # Pedimos la opción y guardamos el número que devuelve la función.
    opcion = elegir_opcion()

    # match compara el valor de opcion con cada case.
    match opcion:

        case 1:
            # Ejecutamos la función que muestra las canciones.
            mostrar_canciones(playlist)

        case 2:
            # Actualizamos el estado popular de todas las canciones.
            actualizar_populares(playlist)

        case 3:
            # Ejecutamos la función que solicita y elimina una canción.
            eliminar_cancion(playlist)

        case 4:
            # Pedimos el nombre que se quiere buscar.
            nombre = input("Ingrese el nombre de la canción: ")

            # Buscamos y guardamos el índice devuelto por la función.
            indice = buscar_cancion(playlist, nombre)

            # Si el índice no es -1, encontramos la canción.
            if indice != -1:
                # Usamos el índice para acceder al diccionario encontrado.
                cancion = playlist[indice]

                # Mostramos los datos de esa canción.
                print("Nombre:", cancion["nombre"])
                print("Duración (min):", cancion["minutos"])
                print("Descargas:", cancion["descargas"])
                print("Popular:", cancion["popular"])

            else:
                # Si el índice es -1, informamos que no existe.
                print("La canción no se encuentra en la playlist")

        case 5:
            # Ejecutamos la función que solicita, valida y agrega una canción.
            agregar_cancion(playlist)

        case 6:
            # El while terminará porque opcion ahora vale 6.
            print("Gracias por usar el gestor de playlist. ¡Hasta luego!")