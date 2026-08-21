"""
* EJERCICIO:
* Utilizando tu lenguaje crea un conjunto de datos y realiza las siguientes
* operaciones (debes utilizar una estructura que las soporte):
* - Añade un elemento al final.
* - Añade un elemento al principio.
* - Añade varios elementos en bloque al final.
* - Añade varios elementos en bloque en una posición concreta.
* - Elimina un elemento en una posición concreta.
* - Actualiza el valor de un elemento en una posición concreta.
* - Comprueba si un elemento está en un conjunto.
* - Elimina todo el contenido del conjunto.
"""
conjunto = {1, 2, 3, 4}
conjunto.add(5)
print(conjunto)

lista = [1, 2, 3, 4]
lista.append(5)

# ------ Añade un elemento al principio. ------
# conjunto[0] = 0
# print(conjunto)

lista.insert(0, 0)
print(f"Añadiendo con el método insert al principio de la lista {lista}.")

lista_texto = ["hola", "hi", "ciao"]
lista.extend(lista_texto)
print(f"Añadiendo elementos en bloque al final {lista}.")

lista_ciudades = ["Valencia", "Madrid", "Seatle"]
lista[3:3] = lista_ciudades
print(lista)

lista.pop(4)
print(lista)
del lista[len(lista) - 2]
print(lista)

lista[len(lista) - 2] = "Bon día"
print(lista)

lista_nueva = ["str", "int", "float"]

if "str" in lista_nueva:
    print("El elemento está en la lista.")
print(f"Está el elemento `str` en la lista? -> {"str" in lista_nueva}")

lista_nueva.clear()
lista.clear()

print(lista)

"""
* DIFICULTAD EXTRA (opcional):
* Muestra ejemplos de las siguientes operaciones con conjuntos:
* - Unión.
* - Intersección.
* - Diferencia.
* - Diferencia simétrica.
"""

conjunto_numeros = {1, 2, 3, 4}
conjunto_letras = {"a", "b", "c", 4}

union_conjuntos = conjunto_numeros.union(conjunto_letras)
print(union_conjuntos)

diferencia = conjunto_numeros.difference(conjunto_letras)
print(diferencia)

diferencia_simetrica = conjunto_numeros.symmetric_difference(conjunto_letras)
print(diferencia_simetrica)

conjunto_numeros.difference_update(conjunto_letras)
print(conjunto_numeros)