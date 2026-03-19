from entidades.perro import Perro
from exceptions.perro_error import PerroError
from colorama import init, Fore
from txtanim import typewriter

init()
try:
    print("Ingresa el nombre del perro")
    nombre = input()

    print("Ingresa el color del perro: ")
    color = input()

    print("¿como hace este perro?")
    onomatopeya = input()

    perro = Perro(nombre, color, onomatopeya)

    saludo = perro.saludar
    #print(Fore.RED, saludo)
    print(saludo)
    typewriter(saludo, speed = 1.5)

except ValueError:
    print("q paso ahi q rollo")
except PerroError as ex:
    print(ex.mensaje)