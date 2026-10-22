def aplica_movimientos_cuenta(
    movimientos: list[tuple[str, float]],
    saldo_inicial: float,
    limite_descubierto: float,
) -> tuple[float, list[tuple[str, float]]]:
    """
    Aplica movimientos sobre una cuenta bancaria con limite de descubierto.

    Un movimiento se rechaza si deja el saldo por debajo de -limite_descubierto.

    Parametros:
    movimientos (list[tuple[str, float]]): Tuplas (concepto, cantidad).
    saldo_inicial (float): Saldo inicial de la cuenta.
    limite_descubierto (float): Limite maximo permitido en negativo.

    Devuelve:
    tuple[float, list[tuple[str, float]]]: Saldo final y lista de rechazados.
    """
    # TODO: Borra este comentario y la instruccion pass, e implementa la funcion
    pass
