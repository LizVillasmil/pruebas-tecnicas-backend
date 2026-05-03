# Ejercicio 01: Agrupador de Anagramas

## Descripción del Problema
Este módulo implementa una función que recibe una lista de palabras y agrupa aquellas que son anagramas entre sí en sublista. 

**Ejemplo de funcionamiento:**
**Entrada:** `["eat", "tea", "tan", "ate", "nat", "bat"]` 
**Salida:** `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]` 

## Análisis de la Solución
Para cumplir con los requisitos de eficiencia y evitar una complejidad cuadrática innecesaria, se utilizó la siguiente estrategia:
1. **Estructura de Datos:** Se empleó un diccionario (`Map`) para agrupar las palabras.
2. **Clave de Agrupación:** La clave única para identificar anagramas consiste en las letras de la palabra ordenadas alfabéticamente.
3. **Complejidad:** El algoritmo recorre la lista una sola vez, clasificando cada palabra en su grupo correspondiente de forma eficiente.

## Requisitos Técnicos
**Lenguaje:** Python.
- **Librerías:** No se requieren dependencias externas.

## Cómo Ejecutar
Para verificar el funcionamiento de la solución, puedes ejecutar el script principal:
```bash
python solution.py