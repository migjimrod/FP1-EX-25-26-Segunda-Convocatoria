from math import factorial
def suma_factoriales_hasta(n: int) -> int | None:
    """
    Calcula la suma de factoriales desde 0 hasta n.

    Si n es negativo, devuelve None.

    Parametros:
    n (int): Limite superior de la suma.

    Devuelve:
    int | None: Suma 0! + 1! + ... + n!, o None si n < 0.
    """
    if n<0:
        return None
    suma_final = 0
    for c in range(n+1):
        suma_final += factorial(c)
    return suma_final
