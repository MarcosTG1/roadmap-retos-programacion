"""
* EJERCICIO:
* Crea dos variables utilizando los objetos fecha (date, o semejante) de tu lenguaje:
* - Una primera que represente la fecha (día, mes, año, hora, minuto, segundo) actual.
* - Una segunda que represente tu fecha de nacimiento (te puedes inventar la hora).
* Calcula cuántos años han transcurrido entre ambas fechas.
"""

import datetime

tz_espanya = datetime.timezone(datetime.timedelta(hours=2))
tz_canarias = datetime.timezone(datetime.timedelta(hours=1))

fecha_actual = datetime.datetime.now(tz_espanya)
fecha_actual_canarias = datetime.datetime.now(tz_canarias)
mi_fecha_nacimiento = datetime.datetime(2004, 10, 22, 21, 30, 45, tzinfo = tz_espanya)
mi_edad_exacta_dias = (fecha_actual - mi_fecha_nacimiento).days
mi_edad_exacta_anyos = mi_edad_exacta_dias // 365
dias_restantes = mi_edad_exacta_dias % 365

print(f"Esta es la fecha de la península: {fecha_actual} y esta la de canarias: {fecha_actual_canarias}")
print(f"Esta es mi edad actual exacta: {mi_edad_exacta_anyos} años y {dias_restantes} días.")

"""
* DIFICULTAD EXTRA (opcional):
* Utilizando la fecha de tu cumpleaños, formatéala y muestra su resultado de
* 10 maneras diferentes. Por ejemplo:
* - Día, mes y año.
* - Hora, minuto y segundo.
* - Día de año.
* - Día de la semana.
* - Nombre del mes.
* (lo que se te ocurra...)
"""

dias_mes_anyo = mi_fecha_nacimiento.strftime("%d-%m-%Y")
print(f"{dias_mes_anyo} y su tipo {type(dias_mes_anyo)}")

hora_minuto_segundo = mi_fecha_nacimiento.strftime("%H:%M:%S")
print(hora_minuto_segundo)

dia_anyo = mi_fecha_nacimiento.strftime("%d del %Y")
print(dia_anyo)

dia_semana = mi_fecha_nacimiento.strftime("Nací un %A")
print(dia_semana)

numero_dia_anyo = mi_fecha_nacimiento.strftime("Se trataba del día %j del año y la semana número %W")
print(numero_dia_anyo)

nombre_zona_horaria = mi_fecha_nacimiento.strftime("%Z")
print(nombre_zona_horaria)