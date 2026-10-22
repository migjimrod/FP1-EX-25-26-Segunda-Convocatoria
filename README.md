# Examen practico - Segunda Convocatoria 2025-26
## Fundamentos de Programacion 1. Grado en Ingenieria Informatica - Inteligencia Artificial (Universidad de Sevilla)

## Instrucciones

1. Completa tu **nombre y apellidos** en el fichero `identificacion.txt`.
2. Activa la opción **Autoguardado (Auto Save)** en el menu Archivo (File).
3. Realiza cada ejercicio número X en el módulo `src/ejercicioX.py`. **No toques los prototipos de las funciones ni los comentarios de documentación**.
4. Asegúrate de comprobar que tu implementación pasa todos los tests. Para ejecutar los tests del ejercicio número X, descomenta la linea `#test_ejercicioX()` que encontrarás al final del módulo `src/tests.py`.
5. Si algún test falla, **utiliza el depurador para tratar de solucionarlo**.

## Ejercicios

### Ejercicio 1 (1,25 puntos)

Implementa la función `suma_factoriales_hasta`, que recibe un entero `n` y devuelve la suma:

`0! + 1! + 2! + ... + n!`

Si `n` es negativo, la función debe devolver `None`. Ten en cuenta, además, que el factorial de `0` es `1`. 

Por ejemplo, para `n = 3`, el resultado es `1 + 1 + 2 + 6 = 10`.

**NOTA:** Se valorará que el ejercicio se resuelva con un único bucle `for` o `while`. 

### Ejercicio 2 (2 puntos)

La codificación **RLE** (*Run-Length Encoding* o codificación por longitud de rachas) es un algoritmo de compresión que sustituye secuencias de caracteres idénticos y consecutivos por el carácter seguido de su número de repeticiones.

Implementa la función `codifica_rle` siguiendo estas reglas:

* **Formato:** Cada racha se representa como `carácter` seguido de `cantidad` (ej. `"aaa"` $\rightarrow$ `"a3"`).
* **Frecuencias unitarias:** Se incluye siempre la cantidad, aunque sea 1 (ej. `"b"` $\rightarrow$ `"b1"`).
* **Sensibilidad:** Distingue entre mayúsculas y minúsculas (ej. `"aA"` $\rightarrow$ `"a1A1"`).
* **Cadena vacía:** Si la entrada es `""`, debe devolver `""`.

**Ejemplos:**
* `"aaabbc"` $\rightarrow$ `"a3b2c1"`
* `"abc"` $\rightarrow$ `"a1b1c1"`
* `""` $\rightarrow$ `""`

### Ejercicio 3 (1,25 puntos)

Implementa la función `dias_laborables_entre`, que recibe `fecha_inicio`, `fecha_fin` y una lista de `festivos`.

Debe devolver el número de días laborables en el intervalo incluyendo extremos, donde laborable significa:
- No es sábado ni domingo.
- No pertenece a la lista `festivos`.

Si `fecha_inicio > fecha_fin`, la función intercambia las fechas antes de hacer el cálculo.

### Ejercicio 4 (1 punto)

Implementa la función `mezcla_listas_alternando`, que recibe dos listas de enteros y devuelve una nueva lista alternando elementos de ambas.

Ejemplo:
- `lista1 = [1, 3, 5]`
- `lista2 = [2, 4, 6, 8]`
- Resultado: `[1, 2, 3, 4, 5, 6, 8]`

Importante:
- No se deben modificar las listas de entrada.
- Cuando una lista se termine, se añaden los elementos restantes de la otra.

### Ejercicio 5 (1,25 puntos)

Implementa la función `es_matriz_simetrica`, que comprueba si una matriz cuadrada no vacía es simétrica.

Una matriz es simétrica si para todo `i, j` se cumple:
`matriz[i][j] == matriz[j][i]`

Si no es cuadrada o está vacía, debe devolver `False`.

### Ejercicio 6 (1,25 puntos)

Implementa la función `aplica_movimientos_cuenta`, que procesa movimientos sobre una cuenta bancaria.

La función recibe:
- `movimientos`: lista de tuplas `(concepto, cantidad)` donde `cantidad` puede ser positiva (ingreso) o negativa (retirada).
- `saldo_inicial`: saldo de partida.
- `limite_descubierto`: cantidad máxima permitida en negativo (por ejemplo `100` implica un mínimo saldo permitido `-100`).

La función debe:
- Aplicar los movimientos en orden.
- Rechazar aquellos que dejen el saldo por debajo del límite permitido.
- Devolver una tupla `(saldo_final, movimientos_rechazados)`.

Por ejemplo, con `saldo_inicial = 100`, `limite_descubierto = 50` y `movimientos = [("ingreso", 200), ("retirada", -400), ("compra", -30)]`, el resultado sería `(270, [("retirada", -400)])`, ya que aplicar `-400` dejaría el saldo en `-300`, por debajo del límite permitido de `-50`.

---
---
### Tupla nombrada `Reserva`

En los siguientes ejercicios se utilizará la siguiente `namedtuple`, que representa reservas en hoteles:

```python
Reserva = namedtuple('Reserva', [
    'hotel',          # de tipo str, indica el nombre del hotel
    'categoria',      # de tipo str, indica la categoría del hotel
    'noches',         # de tipo int, indica el número de noches de la reserva
    'precio_noche',   # de tipo float, indica el precio por noche
    'fecha_entrada'   # de tipo date, indica la fecha de entrada
])
```

### Ejercicio 7 (1 punto)

Implementa la función `total_reservas_ultimos_dias`, que recibe una lista de reservas, un entero `dias` y una `fecha_actual`.

Debes sumar el coste total (`noches * precio_noche`) de las reservas con `fecha_entrada` dentro de los últimos `dias` anteriores a `fecha_actual`, incluyendo los días límite.

Por ejemplo, con `fecha_actual = date(2026, 6, 10)`, `dias = 5` y una lista de reservas con `fecha_entrada` en `date(2026, 6, 7)` (2 noches a 80€) y `date(2026, 6, 8)` (3 noches a 50€), el resultado sería `160 + 150 = 310`, ya que ambas fechas están dentro de los últimos 5 días (del `2026-06-05` al `2026-06-10` inclusive).

### Ejercicio 8 (1 punto)

Implementa la función `categoria_con_mas_noches`, que recibe una lista de reservas y devuelve una tupla `(categoria, total_noches)` con la categoría que acumula mas noches.

Si la lista esta vacia, devuelve `None`.

Por ejemplo, si `reservas = [Reserva('Hotel A', '4 estrellas', 2, 80.0, date(2026, 6, 7)), Reserva('Hotel B', '4 estrellas', 3, 90.0, date(2026, 6, 8)), Reserva('Hotel C', '3 estrellas', 1, 60.0, date(2026, 6, 9))]`, el resultado seria `('4 estrellas', 5)`.