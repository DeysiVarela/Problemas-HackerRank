# Problemas de HackerRank — Estructuras de Datos

Soluciones en **Python 3** para dos retos de estructuras de datos en HackerRank, con pruebas locales incluidas.

## Problemas incluidos

| # | Problema | Estructura / Algoritmo | Complejidad Temporal | Complejidad Espacial | Archivo |
|---|----------|------------------------|----------------------|----------------------|---------|
| 1 | [Cycle Detection](https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem) | Lista simplemente enlazada / Algoritmo de Floyd (Liebre y Tortuga) | `O(n)` | `O(1)` | [`cycle_detection.py`](./cycle_detection.py) |
| 2 | [Largest Rectangle](https://www.hackerrank.com/challenges/largest-rectangle/problem) | Pila monotónica (*Monotonic Stack*) | `O(n)` | `O(n)` | [`largest_rectangle.py`](./largest_rectangle.py) |

---

## Descripción de las soluciones

### 1. Cycle Detection (`cycle_detection.py`)
Determina si una lista simplemente enlazada contiene un ciclo a partir del nodo `head`.
- Utiliza dos punteros: `slow` (avanza 1 nodo por iteración) y `fast` (avanza 2 nodos por iteración).
- Si ambos punteros se encuentran, existe un ciclo (`True`). Si `fast` alcanza `None`, la lista termina normalmente (`False`).

### 2. Largest Rectangle (`largest_rectangle.py`)
Calcula el área del rectángulo más grande que se puede formar sobre un conjunto de edificios adyacentes representados por sus alturas en el arreglo `h`.
- Mantiene una pila con los índices de edificios en orden creciente de altura.
- Cada vez que encuentra un edificio más bajo, desapila alturas mayores y calcula el área máxima posible con cada una hasta el índice actual.

---

## Ejecución local

Requiere **Python 3**. Desde la carpeta raíz del repositorio:

```bash
python cycle_detection.py
python largest_rectangle.py
```

### Salida esperada

```text
Prueba 1 (con ciclo): True
Prueba 2 (sin ciclo): False
```

```text
Área máxima [1, 2, 3, 4, 5]: 9
Área máxima [3, 2, 3]: 6
```
