import unittest
# Importamos la función 
from solution import group_anagrams

class TestAnagramGrouping(unittest.TestCase):

    def test_basic_example(self):
        """Prueba el ejemplo proporcionado en el documento [cite: 47]"""
        input_data = ["eat", "tea", "tan", "ate", "nat", "bat"]
        # El orden de las sublistas puede variar, por eso verificamos la longitud
        result = group_anagrams(input_data)
        self.assertEqual(len(result), 3)

    def test_empty_list(self):
        """Caso borde: Lista vacía """
        self.assertEqual(group_anagrams([]), [])

    def test_single_element(self):
        """Caso borde: Lista con un solo elemento """
        self.assertEqual(group_anagrams(["abc"]), [["abc"]])

    def test_no_anagrams(self):
        """Caso borde: Palabras sin anagramas entre sí"""
        input_data = ["abc", "def", "ghi"]
        result = group_anagrams(input_data)
        self.assertEqual(len(result), 3)
        self.assertIn(["abc"], result)

    def test_identical_words(self):
        """Caso borde: Palabras exactamente iguales """
        input_data = ["abc", "abc"]
        self.assertEqual(group_anagrams(input_data), [["abc", "abc"]])

if __name__ == "__main__":
    unittest.main()