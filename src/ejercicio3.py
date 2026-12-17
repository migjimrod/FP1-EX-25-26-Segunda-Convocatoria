from datetime import date,timedelta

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
    if fecha_inicio > fecha_fin:
        fecha_inicio,fecha_fin =fecha_fin,fecha_inicio
    dias_laborables = 0
    while fecha_inicio<=fecha_fin:
        if not fecha_inicio in festivos:
            if fecha_inicio.weekday()<5:
                dias_laborables += 1
        fecha_inicio += timedelta(days=1)
    return dias_laborables

    
