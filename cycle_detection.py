class SinglyLinkedListNode:
    def __init__(self, node_data):
        self.data = node_data
        self.next = None


# --- COPIAR DESDE AQUÍ PARA HACKERRANK ---
def has_cycle(head):
    # Si la lista está vacía o tiene un solo nodo sin ciclo
    if head is None or head.next is None:
        return False

    # Algoritmo de Floyd (Liebre y Tortuga)
    slow = head  # Avanza 1 paso a la vez
    fast = head  # Avanza 2 pasos a la vez

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        # Si ambos punteros se encuentran, existe un ciclo
        if slow == fast:
            return True

    # Si fast llega al final (None), no hay ciclo
    return False
# --- HASTA AQUÍ ---


# Bloque de prueba local para ejecutar en Antigravity
if __name__ == "__main__":
    # Caso 1: Lista con ciclo (1 -> 2 -> 3 -> vuelve a 2)
    n1 = SinglyLinkedListNode(1)
    n2 = SinglyLinkedListNode(2)
    n3 = SinglyLinkedListNode(3)
    n1.next = n2
    n2.next = n3
    n3.next = n2  # Ciclo
    print("Prueba 1 (con ciclo):", has_cycle(n1))  # Esperado: True

    # Caso 2: Lista sin ciclo (1 -> 2 -> 3 -> None)
    a1 = SinglyLinkedListNode(1)
    a2 = SinglyLinkedListNode(2)
    a3 = SinglyLinkedListNode(3)
    a1.next = a2
    a2.next = a3
    print("Prueba 2 (sin ciclo):", has_cycle(a1))  # Esperado: False
