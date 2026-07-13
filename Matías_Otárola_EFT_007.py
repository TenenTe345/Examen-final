peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Destino Final 7', 'Terror', 90, 'A', 'Español', False],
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


def CuposGen(genero):
    total=0
    for id, pelicula in peliculas.items():
         if genero=peliculas[1]
           for id, CuposGen in cartelera.items()

def PrecioRan(preci_min, preci_max):
     total[0]:
     preci_min=input("Ingrese el precio minimo de la pelicula: ")
     preci_max=input("Ingrese el precio maximo de la pelicula: ")


def ActuPrec():
     codigo=int=input(codigo, nue_precio):
     codigo=input("Ingrese el codigo de la pelicula").capitalize
     nue_precio=int(input("Introzduzca nuevo precio para actualizar"))
     if  codigo==codigo:
          
def AgrePeli(titulo, codigo, genero, tiempo, clasificacion, idioma, es_3D, precio, cupos):
     titulo=NomPeli()=("Cual es el nombre de la peli?")
     codigo=CodePeli()=("Ingrese el codigo de la peli")
     genero=GenPeli()=("Ingrese género de la pelicuLa")
     tiempo=DuraPeli("Cuanto dura la pelicula?")
     clasificacion=edad("Clasificación de edad de la pelicula")
     idioma=idiom("Ingrese el idioma de la peliu")
     es_3D=en_3D()=("Es en 3D? (Y/N)")
     
     precio=PreciPeli()
     cupos=EspaCine()
     peliculas[codigo]=[{titulo, codigo, genero, tiempo, clasificacion, idioma, es_3D, precio, cupos}, False]
     cartelera[codigo]

def ElimiPeli():
    print("Eliminando pelicula...")
    codigo=ElimiPeli("Ingrese el nombre de la pelicula que desea eliminar").upper()
    del peliculas[codigo]
    del cartelera[codigo]
    print(f"La pelicula {codigo} ha sido eliminada del sistema")

def opP ():
    while True:
        try:
            opP=int(input("Elija una opción"))
        except ValueError as e:
            print("ERROR, número mayor o igual a 0")
            return False
        
def MenuPrin():
        print("Escoja una opción")
        print("1. Cupos por género")
        print("2. Rango de película por el precio)")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir del sistema")
def MenuPeli():
     while True:
          try:
               MenuPeli()
               op=opci(input("Seleccione una opcion"))
               match op:
                    case 1:
                         CuposGen()
                    case 2:
                         PrecioRan()
                    case 3:
                         ActuPrec()
                    case 4:
                         AgrePeli()
                    case 5:
                         ElimiPeli()
                    case 6:
                         print("Saliendo del sistema...")
                         break
                    case _:
          except ValueError as e:
                print("ERROR, elija una opciónn Válida")
                return False