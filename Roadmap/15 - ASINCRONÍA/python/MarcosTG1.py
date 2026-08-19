"""
* EJERCICIO:
* Utilizando tu lenguaje, crea un programa capaz de ejecutar de manera
* asíncrona una función que tardará en finalizar un número concreto de
* segundos parametrizables. También debes poder asignarle un nombre.
* La función imprime su nombre, cuándo empieza, el tiempo que durará
* su ejecución y cuando finaliza.
"""

import asyncio
from datetime import datetime as dt 

async def task(name_task: str, delay: int):

    # try:
    #     delay = int(input("Cuántos segundos quieres de delay? "))
    # except ValueError:
    #     print("Debes introducir un número entero.")
    #     return await mostrar_nombre()

    print(f"Este es el nombre de la tarea: {name_task}, en {delay} segundos vuelvo a hablarte. He empezado en {dt.now().strftime("%H:%M:%S")}")
    await asyncio.sleep(delay)
    print(f"La tarea {name_task} ha terminado en {dt.now().strftime("%H:%M:%S")}")


"""
* DIFICULTAD EXTRA (opcional):
* Utilizando el concepto de asincronía y la función anterior, crea
* el siguiente programa que ejecuta en este orden:
* - Una función C que dura 3 segundos.
* - Una función B que dura 2 segundos.
* - Una función A que dura 1 segundo.
* - Una función D que dura 1 segundo.
* - Las funciones C, B y A se ejecutan en paralelo.
* - La función D comienza su ejecución cuando las 3 anteriores han finalizado.
"""

async def main():

    await asyncio.gather(
        task("C", 3),
        task("B", 2),
        task("A", 1)
    )
    await task("D", 1)




if __name__ == "__main__":
    asyncio.run(main())