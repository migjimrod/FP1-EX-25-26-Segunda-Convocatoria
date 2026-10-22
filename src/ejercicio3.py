from datetime import date


def dias_laborables_entre(fecha_inicio: date, fecha_fin: date, festivos: list[date]) -> int:
    """
    Calcula cuantos dias laborables hay entre dos fechas (incluyendo extremos).

    Un dia laborable no es sabado, no es domingo y no aparece en festivos.
    Si fecha_inicio > fecha_fin, se intercambian.

    Parametros:
    fecha_inicio (date): Fecha inicial.
    fecha_fin (date): Fecha final.
    festivos (list[date]): Lista de fechas festivas.

    Devuelve:
    int: Numero de dias laborables del intervalo.
    """
    # TODO: Borra este comentario y la instruccion pass, e implementa la funcion
    pass
