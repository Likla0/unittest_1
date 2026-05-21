import os
import sys
import unittest

# Добавляем папку src в пути поиска модулей Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from qautils.slugify import slugify


class TestSlugify(unittest.TestCase):

    def test_lower_case(self):
        """Приводит строку к нижнему регистру"""
        self.assertEqual(slugify("Hello"), "hello")

    def test_replace_spaces_and_underscores(self):
        """Пробелы и символы _ заменяет на -"""
        self.assertEqual(slugify("hello world_test"), "hello-world-test")

    def test_remove_extra_characters(self):
        """Удаляет все символы, кроме латинских букв, цифр и дефиса"""
        self.assertEqual(slugify("hello@world!2026"), "helloworld2026")

    def test_collapse_hyphens(self):
        """'Схлопывает' подряд идущие дефисы в один"""
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_trim_hyphens(self):
        """Обрезает дефисы в начале и в конце"""
        self.assertEqual(slugify("-hello-world-"), "hello-world")

    def test_empty_result(self):
        """Для строки, которая после очистки стала пустой, возвращает пустую строку"""
        self.assertEqual(slugify("!!!"), "")

    def test_provided_examples(self):
        """Проверка примеров из задания"""
        self.assertEqual(slugify("Hello, world!"), "hello-world")
        self.assertEqual(slugify("  multiple   spaces  "), "multiple-spaces")
        self.assertEqual(slugify("Already_slug"), "already-slug")
        self.assertEqual(slugify("---A---B---"), "a-b")
        self.assertEqual(slugify("!!!"), "")


if __name__ == "__main__":
    unittest.main()
