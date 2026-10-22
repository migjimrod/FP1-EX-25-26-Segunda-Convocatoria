from collections import namedtuple
from datetime import date

Reserva = namedtuple('Reserva', [
    'hotel',        # tipo str
    'categoria',    # tipo str
    'noches',       # tipo int
    'precio_noche', # tipo float
    'fecha_entrada' # tipo date
])

def total_reservas_ultimos_dias(reservas: list[Reserva], dias: int, fecha_actual: date) -> float:
    """
    Suma el coste total de las reservas cuya fecha de entrada esta dentro
    de los ultimos dias anteriores a fecha_actual.

    El coste de una reserva es: noches * precio_noche.

    Parametros:
    reservas (list[Reserva]): Lista de reservas.
    dias (int): Numero de dias hacia atras desde fecha_actual.
    fecha_actual (date): Fecha de referencia.

    Devuelve:
    float: Importe total de las reservas que cumplen el criterio.
    """
    # TODO: Borra este comentario y la instrucción pass, e implementa la función
    pass