# Ejercicio 02: Simulador de Sistema de Colas con Prioridad

## 
Este módulo simula el sistema de atención al cliente de un banco donde se gestionan tres niveles de prioridad: **VIP (1)**, **Preferencial (2)** y **Regular (3)**. El objetivo es garantizar que los clientes sean atendidos siguiendo estrictamente su nivel de importancia y, en caso de empate en prioridad, su orden de llegada.

## Solución
Para este desarrollo se aplicaron los siguientes criterios técnicos:

**Estructura de Datos:** Se utilizó un diccionario de listas para representar las colas. Cada clave del diccionario corresponde a un nivel de prioridad, lo que permite una organización clara y un acceso eficiente.
**Lógica de Priorización:** Se implementó una búsqueda lineal sobre los niveles de prioridad (del 1 al 3) durante el proceso de extracción (`dequeue`).
**Cumplimiento de Restricciones:** No se utilizaron librerías externas como `heapq`, cumpliendo con el requisito de utilizar únicamente estructuras de datos estándar del lenguaje.

## Funcionalidades
La clase `CustomerQueue` incluye los siguientes métodos:
* `enqueue(name, priority)`: Registra un cliente en su categoría correspondiente.
* `dequeue()`: Remueve y retorna el nombre del siguiente cliente según las reglas de negocio. Si no hay clientes, retorna `None`.
