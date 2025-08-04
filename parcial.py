from super_heroes_data import superheroes
from queue import Queue
#Ejercicio 1: Dado una lista simple de python (array) de 15 superheroes realizar dos funciones recursivas:
#Funcion recursiva  para buscar, determinar si Capitan America esta en la lista.
#Funcion recursiva para listar los superheroes de la lista.

Superheroes = ["Black Panther", "Daredevil", "Iron Man", "Ant Man", "Hulk", "Black Widow", "Capitan America", "Deadpool", "Dr Strange", "Falcon", "Gamora", "Groot", "Hawkeye", "Iron Fist", "Punisher"]

def capitan_america (lista, buscar): 
    if lista == []:
        return False
    elif lista[0] == "Capitan America":
        return True
    else:
        return capitan_america(lista[1:], buscar)
    
encontrar = capitan_america(Superheroes, "Capitan America")

print ("Capitan America se encuentra en la lista: ", encontrar)

def listar (lista):
    if lista == []:
        return []
    else:
        print(lista[0])
        listar(lista[1:])

lista = listar(Superheroes)

print(lista)

#Ejercicio 2
#1- Listado ordenado de manera ascendente por nombre de los personajes.
def orden_nombres(personaje):
    return personaje["name"]

ordenados = sorted(superheroes, key = orden_nombres)
print(ordenados)

#2- Determinar en que posicion esta The Thing y Rocket Raccoon.

nombres =[personaje["name"] for personaje in superheroes]
posicion_the_thing = nombres.index("The Thing") if "The Thing" in nombres else "No esta"
posicion_rocket_raccoon = nombres.index("Rocket Raccoon") if "Rocket Raccoon" in nombres else "No esta"


print(f"The Thing: {posicion_the_thing}")
print(f"Rocket Raccoon: {posicion_rocket_raccoon}")

#3 Listar todos los villanos de la lista.

villanos = []
for personaje in superheroes:
    if personaje["is_villain"]:
        villanos.append(personaje)

for personaje in villanos:
    print (personaje["name"])

#4 Poner todos los villanos en una cola para determinar luego cuales aparecieron antes de 1980.

queue_villanos = Queue()

for personaje in superheroes:
    if personaje["is_villain"]:
        queue_villanos.put(personaje)

#5 Listar los superheores que comienzan con  Bl, G, My, y W.

iniciales = ("Bl", "G", "My", "W")
for personaje in superheroes:
    for inicial in iniciales:
        if personaje["name"].startswith(inicial):
            print(personaje["name"])
            break  

#6 Listado de personajes ordenado por nombre real de manera ascendente de los personajes.

def por_nombre_real(personaje):
    return personaje["real_name"] or ""

ordenados_nombre_real = sorted(superheroes, key = por_nombre_real)
print (ordenados_nombre_real)

#7 Listado de superheroes ordenados por fecha de aparición.

def fecha_aparicion(personaje):
    return personaje["first_appearance"]
orden_fecha = sorted(superheroes, key= fecha_aparicion)

#8 Modificar el nombre real de Ant Man a Scott Lang.

for personaje in superheroes:
    if personaje["name"] == "Ant Man":
        personaje["real_name"] = "Scott Lang"
        print("El nombre de Ant Man fue actualizado")
        break

#9 Mostrar los personajes que en su biografia incluyan la palabra time-traveling o suit.

for personajes in superheroes:
    bio = personaje["short_bio"]
    if "time-traveling" in bio or "suit" in bio:
        print(personaje["name"])


#10 Eliminar a Electro y Baron Zemo de la lista y mostrar su información si estaba en la lista.
