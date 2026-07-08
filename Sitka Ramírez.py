
def leerOpcion():
    try:

        opcion = int(input("Ingrese una opción: "))
        if opcion > 0 and opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")


    except ValueError:
        print("Debe seleccionar una opción válida")

def cupos_genero(genero, peliculas, cartelera):

    genero.lower()

    for (clave, genero) in peliculas.keys:
        for clave in cartelera:
            print (f"{clave} y {genero}")

def validarCodigo(codigo):
    if codigo.strip() == " ":
        return False
    else:
        return True
    
def validarTitulo(titulo):
    if titulo.strip() == " ":
        return False
    else:
        return True

def validarGenero(genero):
    if genero.strip() == " ":
        return False
    else:
        return True

def validarDuracion(duracion):

    if duracion > 0:
        return True
    else:
        return False

def validarClasificacion(clasificacion):
    if clasificacion == "A" or clasificacion == "B" or clasificacion == "C":
        return True
    else:
        return False

def validarIdioma(idioma):
    if idioma.strip() == " ":
        return False
    else:
        return True

def validar3d(es_3d):
    if es_3d == "s".lower():
        return True
    else:
        return False

def validarPrecio(precio):
    if precio > 0:
        return True
    else:
        return False
    
def validarCupos(cupos):
    if cupos >= 0:
        return True
    else:
        return False


def busqueda_precio(p_min,p_max):
    print ("Hola")

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):

    pelicula = {codigo: [titulo, genero, duracion, clasificacion, idioma, es_3d]}

    peliculas.append(pelicula)

    cartelera = {codigo: [precio, cupos]}

    cartelera.append(cartelera)

    print ("Película agregada")

def eliminar_pelicula(codigo):

    for codigo in peliculas.keys():
        del codigo 
    for codigo in cartelera.keys():
        del codigo

    print ("Película eliminada")



peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}

while True:

    print(" ========== MENÚ PRINCIPAL ==========")        
    print("1. Cupos por género")         
    print("2. Búsqueda de películas por rango de precio")         
    print("3. Actualizar precio de película")         
    print("4. Agregar película")     
    print("5. Eliminar película")   
    print("6. Salir")   
    print("=====================================")

    opcion = leerOpcion()

    if opcion == 1:
        generoBuscar = input("Ingrese un genero a buscar: ")
        cupos_genero(generoBuscar, peliculas, cartelera)
    elif opcion == 2:
        try:

            precioMinimo = int(input("Ingrese precio minimo: "))
            precioMaximo = int(input("Ingrese precio maximo: "))

            if precioMinimo <=0 or precioMaximo <=0:
                print ("Debe ingresar valores positivos")
            else:
                busqueda_precio(precioMinimo,precioMaximo)

        except ValueError:
            print ("Debe ingresar valores enteros")

    elif opcion == 4:
        codigo = input("Ingrese un codigo: ")
        titulo = input("Ingrese un titulo: ")
        genero = input("Ingrese un genero: ")
        duracion = int(input("Ingrese la duración: "))
        clasificacion = input("Ingrese clasificacion: ")
        idioma = input("Ingrese el idioma: ")
        es_3d = input("¿Su pelicula es en 3d? ('s' o 'n'): ")
        precio = int(input("Ingrese el precio: "))
        cupos = int(input("Ingrese cantidad de cupos disponibles: "))

        validarCodigo(codigo)
        validarTitulo(titulo)
        validarGenero(genero)
        validarDuracion(duracion)
        validarClasificacion(clasificacion)
        validarIdioma(idioma)
        validar3d(es_3d)
        validarPrecio(precio)
        validarCupos(cupos)

        if codigo == True and titulo == True and genero == True and duracion == True and clasificacion == True and idioma == True and es_3d == True and precio == True and cupos == True:
            agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)
        else:
            print("El código ya existe")

    elif opcion == 5:

        codigoEliminar = input("Ingrese codigo a eliminar: ")

        eliminar_pelicula(codigoEliminar)



    elif opcion == 6:
        print("Programa finalizado.")
        break






