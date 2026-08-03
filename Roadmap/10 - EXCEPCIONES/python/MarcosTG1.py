"""
* EJERCICIO:
* Explora el concepto de manejo de excepciones según tu lenguaje.
* Fuerza un error en tu código, captura el error, imprime dicho error
* y evita que el programa se detenga de manera inesperada.
* Prueba a dividir "10/0" o acceder a un índice no existente
* de un listado para intentar provocar un error.
"""



try:
    # print(10/0)
    # mi_lista = [1, 2, 3, 4, 5]
    # print(mi_lista[5])

    for i in 7654:
        print("probando")

except Exception as error:
    print(f"Cagaste por esto: {error} {type(error).__name__}")


"""
* DIFICULTAD EXTRA (opcional):
* Crea una función que sea capaz de procesar parámetros, pero que también
* pueda lanzar 3 tipos diferentes de excepciones 

(una de ellas tiene que
* corresponderse con un tipo de excepción creada por nosotros de manera
* personalizada, y debe ser lanzada de manera manual) en caso de error.

* - Captura todas las excepciones desde el lugar donde llamas a la función.
* - Imprime el tipo de error.
* - Imprime si no se ha producido ningún error.
* - Imprime que la ejecución ha finalizado.
"""

class NumeroMolon(Exception):
    print("Detente, ese número es muy molon")

def procesar(numero_1: int, numero_2: int, palabra_1: str):

    contador_de_errores = 0

    try:
        resultado = (numero_1/0)
        print("Enhorabuena, todo esta fino\n")
        
    except ZeroDivisionError as error_1:
        print(f"El primer error capturado ha sido {error_1}\n")
        contador_de_errores += 1
    try:
        print("Enhorabuena, todo esta fino\n")
        for numero in range(numero_2):
            print(f"{numero}\n")
    except TypeError as error_2: # TypeError
        print(f"El segundo error capturado ha sido {error_2}\n")
        contador_de_errores += 1

    if numero_1 == 7:
        contador_de_errores += 1
        raise NumeroMolon()

    match contador_de_errores:
        case 0:
            print("Enhorabuena ningun eror en el programa")
        case 1:
            print("Un error durante la ejecución")
        case 2:
            print("Dos errores durante la ejecución")
        case 3:
            print("Tres errores durante la ejecución")

try:   
    procesar(7, 15, "ESPAÑA")
except NumeroMolon as e:
    print(f"Tuvo este fallo: {type(e).__name__}")
finally:
    print("Ejecución terminada")