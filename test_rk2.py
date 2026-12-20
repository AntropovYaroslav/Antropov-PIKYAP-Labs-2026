import unittest
from rk2 import (orchestras, musicians, mus_orch,
                 task_d1, task_d2, task_d3)


class TestRK2(unittest.TestCase):
    def test_d1(self):
        expected = [
            ('Соколов', 'Академический оркестр'),
            ('Попов', 'Камерный оркестр'),
            ('Волков', 'Духовой оркестр'),
        ]
        self.assertEqual(task_d1(orchestras, musicians), expected)

    def test_d2(self):
        expected = [
            ('Академический оркестр', 57500.0),
            ('Камерный оркестр', 50000.0),
            ('Духовой оркестр', 46000.0),
        ]
        self.assertEqual(task_d2(orchestras, musicians), expected)

    def test_d3(self):
        expected = {
            'Академический оркестр': ['Соколов', 'Морозова'],
            'Альтернативный оркестр': ['Соколов', 'Лебедев', 'Волков'],
        }
        self.assertEqual(task_d3(orchestras, musicians, mus_orch),
                         expected)


if __name__ == '__main__':
    unittest.main()
