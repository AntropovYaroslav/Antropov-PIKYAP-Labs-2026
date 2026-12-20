from operator import itemgetter


class Musician:
    def __init__(self, id, fio, salary, orch_id):
        self.id = id
        self.fio = fio
        self.salary = salary
        self.orch_id = orch_id


class Orchestra:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class MusOrch:
    def __init__(self, orch_id, mus_id):
        self.orch_id = orch_id
        self.mus_id = mus_id


orchestras = [
    Orchestra(1, 'Академический оркестр'),
    Orchestra(2, 'Камерный оркестр'),
    Orchestra(3, 'Духовой оркестр'),
    Orchestra(4, 'Альтернативный оркестр'),
]
musicians = [
    Musician(1, 'Соколов', 60000, 1),
    Musician(2, 'Морозова', 55000, 1),
    Musician(3, 'Лебедев', 48000, 2),
    Musician(4, 'Попов', 52000, 2),
    Musician(5, 'Никитина', 45000, 3),
    Musician(6, 'Волков', 47000, 3),
]
mus_orch = [
    MusOrch(1, 1), MusOrch(1, 2), MusOrch(2, 3),
    MusOrch(2, 4), MusOrch(3, 5), MusOrch(3, 6),
    MusOrch(4, 1), MusOrch(4, 3), MusOrch(4, 6),
]


def task_d1(orchestras, musicians):
    return [(m.fio, o.name) for o in orchestras
            for m in musicians
            if m.orch_id == o.id and m.fio.endswith('ов')]


def task_d2(orchestras, musicians):
    result = []
    for o in orchestras:
        salaries = [m.salary for m in musicians if m.orch_id == o.id]
        if salaries:
            avg = round(sum(salaries) / len(salaries), 2)
            result.append((o.name, avg))
    return sorted(result, key=itemgetter(1), reverse=True)


def task_d3(orchestras, musicians, mus_orch):
    result = {}
    for o in orchestras:
        if o.name.startswith('А'):
            result[o.name] = [m.fio for mo in mus_orch
                              for m in musicians
                              if mo.orch_id == o.id and m.id == mo.mus_id]
    return result


def main():
    print('Задание Д1')
    print(task_d1(orchestras, musicians))
    print('\nЗадание Д2')
    print(task_d2(orchestras, musicians))
    print('\nЗадание Д3')
    print(task_d3(orchestras, musicians, mus_orch))


if __name__ == '__main__':
    main()
