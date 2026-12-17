from collections import defaultdict
def codifica_rle(texto: str) -> str:
    """
    Codifica una cadena usando RLE simple.

    Cada bloque se representa como caracter seguido de cantidad,
    incluyendo los casos en los que la cantidad es 1.

    Parametros:
    texto (str): Cadena de entrada.

    Devuelve:
    str: Cadena codificada en formato RLE.
    """
    if texto == "":
        return ""
    lista = ""
    contador = 1
    for c in range(len(texto)-1):
        if texto[c] == texto[c+1]:
            contador += 1 
        else:
            lista += (f"{texto[c]}{contador}")
            contador=1 
    lista += (f"{texto[-1]}{contador}") 
    return lista
    

