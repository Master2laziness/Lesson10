import pytest
import unittest
from game_loto import Loto1

class testLoto1(unittest.TestCase):
    def setUp(self):
        #print('Выполняется перед каждым тестом')
        self.loto1 = Loto1()
        # переменная список случайных чисел находится внутри кода
        # заполняется при инициализации объекта
        # нужна для теста №5
        self.bag_numbers = self.loto1.bag_numbers
        #pass

    def tearDown(self):
        #print('Выполняется после каждого теста')
        del self.loto1

    # тест 1, список выпавших чисел должен быть быть больше 15 и меньше 21
    def test_init(self):
        #self.assertEqual(self.loto1.ticket, [])
        #print(self.loto1.bag_numbers)
        assert len(self.loto1.bag_numbers) > 15 and len(self.loto1.bag_numbers) < 21

    # тест 2, длина билета должна быть 15
    def test_generate_numbers(self):
        test_tiket = Loto1.generate_numbers(self)
        assert len(test_tiket) == 15

    # тест 3, длина билета должна быть 26
    def test_format_numbers_ticket(self):
        test_tiket_0 = Loto1.generate_numbers(self)
        test_tiket = Loto1.format_numbers_ticket(self, test_tiket_0)
        assert len(test_tiket) == 27

    # тест 4, грязная функция next_number()
    # запрашивает ответ пользователя, считает ходы, удаляет выпавшие номера
    # return у неё нет явного

    # тест 5, результы проверки билетов, значение от 0 до 15
    def test_check_ticket(self):
        test_tiket = Loto1.generate_numbers(self)
        test_result = Loto1.check_ticket(self, test_tiket)
        assert test_result >= 0 and test_result < 16
        #print(f'\n тест 5: ', test_result)