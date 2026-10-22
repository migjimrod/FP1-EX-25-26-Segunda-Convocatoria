from datetime import date

from ejercicio1 import suma_factoriales_hasta
from ejercicio2 import codifica_rle
from ejercicio3 import dias_laborables_entre
from ejercicio4 import mezcla_listas_alternando
from ejercicio5 import es_matriz_simetrica
from ejercicio6 import aplica_movimientos_cuenta
from ejercicio7 import total_reservas_ultimos_dias, Reserva
from ejercicio8 import categoria_con_mas_noches


def test_ejercicio1():
    print("Probando suma_factoriales_hasta...", flush=True, end="")
    assert suma_factoriales_hasta(-1) is None
    assert suma_factoriales_hasta(0) == 1
    assert suma_factoriales_hasta(3) == 10
    assert suma_factoriales_hasta(5) == 154
    print("OK", flush=True)


def test_ejercicio2():
    print("Probando codifica_rle...", flush=True, end="")
    assert codifica_rle("") == ""
    assert codifica_rle("a") == "a1"
    assert codifica_rle("aaabbc") == "a3b2c1"
    assert codifica_rle("abccccdaa") == "a1b1c4d1a2"
    print("OK", flush=True)


def test_ejercicio3():
    print("Probando dias_laborables_entre...", flush=True, end="")
    festivos = [date(2026, 6, 4)]
    # Semana 1-7 junio 2026: laborables 1,2,3,4,5; quitando festivo dia 4 => 4
    assert dias_laborables_entre(date(2026, 6, 1), date(2026, 6, 7), festivos) == 4
    assert dias_laborables_entre(date(2026, 6, 7), date(2026, 6, 1), festivos) == 4
    assert dias_laborables_entre(date(2026, 6, 6), date(2026, 6, 7), festivos) == 0
    # Semana 1-14 junio 2026: laborables 1,2,3,4,5,8,9,10,11,12; quitando festivo dia 4 => 9
    assert dias_laborables_entre(date(2026, 6, 1), date(2026, 6, 14), festivos) == 9

    print("OK", flush=True)


def test_ejercicio4():
    print("Probando mezcla_listas_alternando...", flush=True, end="")
    l1 = [1, 3, 5]
    l2 = [2, 4, 6, 8]
    assert mezcla_listas_alternando(l1, l2) == [1, 2, 3, 4, 5, 6, 8]
    assert mezcla_listas_alternando([], [7, 8]) == [7, 8]
    assert mezcla_listas_alternando([9], []) == [9]

    # No se deben modificar las listas originales
    c1 = l1.copy()
    c2 = l2.copy()
    mezcla_listas_alternando(l1, l2)
    assert l1 == c1
    assert l2 == c2
    print("OK", flush=True)


def test_ejercicio5():
    print("Probando es_matriz_simetrica...", flush=True, end="")
    assert es_matriz_simetrica([]) is False
    assert es_matriz_simetrica([[1]]) is True
    assert es_matriz_simetrica([[1, 2], [2, 1]]) is True
    assert es_matriz_simetrica([[1, 2], [3, 1]]) is False
    assert es_matriz_simetrica([[1, 0, 2], [0, 5, 0], [2, 0, 5]]) is True
    assert es_matriz_simetrica([[1, 0, 2], [1, 5, 0], [2, 0, 5]]) is False
    assert es_matriz_simetrica([[1, 0, 2], [0, 5, 0]]) is False
    print("OK", flush=True)


def test_ejercicio6():
    print("Probando aplica_movimientos_cuenta...", flush=True, end="")
    movimientos = [("nomina", 1000.0), ("alquiler", -700.0), ("compra", -450.0), ("devolucion", 50.0)]
    saldo, rechazados = aplica_movimientos_cuenta(movimientos, 100.0, 200.0)
    # saldo inicial 100 -> 1100 -> 400, compra rechazada (quedaria -50? no, si se aplica queda -50: aceptable)
    # corregido: con limite 200, -50 es valido, no rechaza; luego devolucion 0
    assert abs(saldo - 0.0) < 0.00001
    assert rechazados == []

    movimientos2 = [("retirada", -250.0), ("super", -60.0), ("ingreso", 40.0)]
    saldo2, rechazados2 = aplica_movimientos_cuenta(movimientos2, 0.0, 100.0)
    assert abs(saldo2 - (-20.0)) < 0.00001
    assert rechazados2 == [("retirada", -250.0)]
    print("OK", flush=True)


def test_ejercicio7():
    print("Probando total_reservas_ultimos_dias...", flush=True, end="")
    fecha_actual = date(2026, 5, 29)
    reservas = [
        Reserva("Hotel A", "Playa", 3, 80.0, date(2026, 5, 29)),
        Reserva("Hotel B", "Ciudad", 2, 70.0, date(2026, 5, 25)),
        Reserva("Hotel C", "Playa", 1, 100.0, date(2026, 5, 20)),
    ]

    # Ultimos 7 dias: incluye 29 y desde el 22
    total = total_reservas_ultimos_dias(reservas, 7, fecha_actual)
    assert abs(total - (3 * 80.0 + 2 * 70.0)) < 0.00001

    # Ultimos 0 dias: solo la fecha actual
    assert abs(total_reservas_ultimos_dias(reservas, 0, fecha_actual) - 240.0) < 0.00001
    print("OK", flush=True)


def test_ejercicio8():
    print("Probando categoria_con_mas_noches...", flush=True, end="")
    assert categoria_con_mas_noches([]) is None

    reservas = [
        Reserva("Hotel A", "Playa", 3, 80.0, date(2026, 5, 29)),
        Reserva("Hotel B", "Ciudad", 2, 70.0, date(2026, 5, 25)),
        Reserva("Hotel C", "Playa", 1, 100.0, date(2026, 5, 20)),
        Reserva("Hotel D", "Rural", 2, 60.0, date(2026, 5, 19)),
    ]
    assert categoria_con_mas_noches(reservas) == ("Playa", 4)
    print("OK", flush=True)


###############################################
# Descomenta las pruebas que quieras ejecutar #
###############################################

#test_ejercicio1()
#test_ejercicio2()
#test_ejercicio3()
#test_ejercicio4()
#test_ejercicio5()
#test_ejercicio6()
#test_ejercicio7()
#test_ejercicio8()
