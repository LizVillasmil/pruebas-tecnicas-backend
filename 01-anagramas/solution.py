def group_anagrams(words):
    """
    Función principal para agrupar palabras que son anagramas entre sí.
    Recibe una lista de strings y retorna una lista de listas.
    """
    # Usamos un diccionario donde la 'clave' será la palabra ordenada 
    # alfabéticamente y el 'valor' será la lista de palabras que coinciden.
    anagrams_map = {}

    for word in words:
        # Paso 1: Normalizar la palabra. Ordenamos sus letras alfabéticamente.
        # Ejemplo: "tea" -> ['a', 'e', 't'] -> "aet"
        sorted_word = "".join(sorted(word))

        # Paso 2: Si la clave no existe en el diccionario, la inicializamos con una lista vacía.
        if sorted_word not in anagrams_map:
            anagrams_map[sorted_word] = []
        
        # Paso 3: Agregamos la palabra original al grupo correspondiente.
        anagrams_map[sorted_word].append(word)

    # Retornamos solo los valores del diccionario (las listas agrupadas).
    return list(anagrams_map.values())

# Ejemplo de prueba manual 
if __name__ == "__main__":
    input_data = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print("Resultado Anagramas:", group_anagrams(input_data))