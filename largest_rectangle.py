# --- COPIAR DESDE AQUÍ PARA HACKERRANK ---
def largestRectangle(h):
    stack = []  # Pila para almacenar índices de edificios en orden creciente de altura
    max_area = 0
    n = len(h)

    for i in range(n):
        # Si el edificio actual es más bajo que el del tope de la pila,
        # cerramos los rectángulos posibles con las alturas mayores anteriores
        while stack and h[i] < h[stack[-1]]:
            altura = h[stack.pop()]
            # Si la pila queda vacía, el rectángulo se extiende desde el índice 0 hasta i
            ancho = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, altura * ancho)

        stack.append(i)

    # Procesar los índices que quedaron en la pila hasta el borde derecho (n)
    while stack:
        altura = h[stack.pop()]
        ancho = n if not stack else n - stack[-1] - 1
        max_area = max(max_area, altura * ancho)

    return max_area
# --- HASTA AQUÍ ---


# Bloque de prueba local para ejecutar en Antigravity
if __name__ == "__main__":
    edificios_1 = [1, 2, 3, 4, 5]
    print("Área máxima [1, 2, 3, 4, 5]:", largestRectangle(edificios_1))  # Esperado: 9

    edificios_2 = [3, 2, 3]
    print("Área máxima [3, 2, 3]:", largestRectangle(edificios_2))        # Esperado: 6
