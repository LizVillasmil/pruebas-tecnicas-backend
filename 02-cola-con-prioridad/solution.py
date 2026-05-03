from typing import Optional

class CustomerQueue:
    """
    Clase para gestionar una cola de atención bancaria con niveles de prioridad:
    1: VIP, 2: Preferencial, 3: Regular.
    """
    def __init__(self):
        # Inicializamos un diccionario donde cada clave es un nivel de prioridad
        # y su valor es una lista (cola) vacía para mantener el orden de llegada.
        self.queues = {
            1: [], # VIP (Máxima prioridad)
            2: [], # Preferencial
            3: []  # Regular (Menor prioridad)
        }

    def enqueue(self, name: str, priority: int) -> None:
        """
        Agrega un cliente a la cola correspondiente según su nivel de prioridad.
        """
        if priority in self.queues:
            self.queues[priority].append(name)
        else:
            print(f"Error: La prioridad {priority} no es válida.")

    def dequeue(self) -> Optional[str]:
        """
        Remueve y retorna el nombre del siguiente cliente a atender.
        Sigue la regla: atender primero prioridades bajas (1 < 2 < 3).
        """
        # Recorremos las colas en orden de importancia (1 al 3)
        for p in [1, 2, 3]:
            # Si la cola actual tiene clientes, atendemos al primero (FIFO)
            if len(self.queues[p]) > 0:
                # .pop(0) elimina y devuelve el primer elemento de la lista
                return self.queues[p].pop(0)
        
        # Si ninguna cola tiene clientes, retornamos None
        return None

# Ejemplo de uso según el taller
if __name__ == "__main__":
    cq = CustomerQueue()
    cq.enqueue("Alice", 3)
    cq.enqueue("Bob", 2)
    cq.enqueue("Charlie", 1)
    cq.enqueue("Dave", 2)

    print("Atendiendo a:", cq.dequeue()) # Debería ser Charlie (VIP)
    print("Atendiendo a:", cq.dequeue()) # Debería ser Bob (Llegó antes que Dave)