class Ship:
    """
    Класс, содержащий информацию о корабле
    """

    def __init__(self, name: str = 'No name', displacement: int = 1000, ship_type: str = 'No type') -> None:
        """
        Конструктор класса

        Args:
            name: наименование
            displacement: водоизмещение
            ship_type: тип корабля
        """

        if displacement <= 0:
            raise ValueError("Водоизмещение должно быть положительным")

        self.__name = name
        self.__displacement = displacement
        self.__ship_type = ship_type

    def set_name(self, name: str) -> None:
        """
        Сеттер наименования

        Args:
             name: наименование
        """

        self.__name = name

    def get_name(self) -> str:
        """
        Геттер наименования

        return:
            int: наименование
        """

        return self.__name

    def set_displacement(self, displacement: int) -> None:
        """
        Сеттер водоизмещения

        Args: displacement: водоизмещение
        """

        if displacement > 0:
            self.__displacement = displacement
        else:
            print("Вы ввели некорректное водоизмещение")

    def get_displacement(self) -> int:
        """
        Геттер водоизмещения

        return:
            int: водоизмещение
        """

        return self.__displacement

    def set_type(self, new_type: str) -> None:
        """
        Сеттер типа корабля

        Args: type: int тип
        """

        self.__ship_type = new_type

    def get_type(self) -> str:
        """
        Геттер типа

        return:
            int: тип
        """

        return self.__ship_type

    def show(self) -> str:
        """
        Функция вывода информации о корабле

        return:
            str: информация о корабле
        """
        return (f'Наименование: {self.get_name()}\n'
                f'Водоизмещение: {self.get_displacement()}\n'
                f'Тип: {self.get_type()}')

    def plus_load(self, weight: int) -> None:
        """
        Погрузка груза на корабль

        param:
            weight: вес груза
        """
        if weight > 0:
            self.set_displacement(self.get_displacement() + weight)
            print('Водоизмещение корабля после погрузки:', self.get_displacement())
        else:
            print('Вес груза должен быть положительным')

    def minus_load(self, weight: int) -> None:
        """
        Разгрузка корабля

        param:
            weight: вес груза
        """
        if weight > 0 and (self.get_displacement() - weight) > 0:
            self.set_displacement(self.get_displacement() - weight)
            print('Водоизмещение корабля после разгрузки:', self.get_displacement())
        else:
            print('Такая разгрузка невозможна')
