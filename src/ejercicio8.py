from collections import namedtuple

Reserva = namedtuple('Reserva', [
    'hotel',        # tipo str
    'categoria',    # tipo str
    'noches',       # tipo int
    'precio_noche', # tipo float
    'fecha_entrada' # tipo date
])

def categoria_con_mas_noches(reservas: list[Reserva]) -> tuple[str, int] | None:
    """
    Determina la categoria con mas noches acumuladas.

    Si la lista esta vacia, devuelve None.

    Parametros:
    reservas (list[Reserva]): Lista de reservas.

    Devuelve:
    tuple[str, int] | None: Tupla (categoria, total_noches) o None.
    """
    # TODO: Borra este comentario y la instrucción pass, e implementa la función
    pass