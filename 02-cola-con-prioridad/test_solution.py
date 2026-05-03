import unittest
from solution import CustomerQueue

class TestCustomerQueue(unittest.TestCase):
    def test_priority_order(self):
        """Prueba que se respete el orden de prioridad (1 > 2 > 3)"""
        cq = CustomerQueue()
        cq.enqueue("Normal", 3)
        cq.enqueue("VIP", 1)
        self.assertEqual(cq.dequeue(), "VIP")
        self.assertEqual(cq.dequeue(), "Normal")

    def test_arrival_order(self):
        """Prueba que a misma prioridad, se respete el orden de llegada"""
        cq = CustomerQueue()
        cq.enqueue("Primero", 2)
        cq.enqueue("Segundo", 2)
        self.assertEqual(cq.dequeue(), "Primero")

    def test_empty_queue(self):
        """Caso borde: Dequeue en una cola vacía debe retornar None"""
        cq = CustomerQueue()
        self.assertEqual(cq.dequeue(), None)

if __name__ == "__main__":
    unittest.main()