from ship import Ship


class Menu:
    """
    Класс меню для взаимодействия пользователя с кораблями.
    """

    def __init__(self, first_ship: Ship, second_ship: Ship) -> None:
        self.ships = [first_ship, second_ship]

    def choose_ship(self) -> Ship:
        """Помогает пользователю выбрать первый или второй корабль."""
        choice = input("Выберите корабль (1 или 2): ").strip()
        while choice not in ('1', '2'):
            print("Ошибка: введите 1 или 2.")
            choice = input("Выберите корабль (1 или 2): ").strip()

        if choice == "1":
            return self.ships[0]
        return self.ships[1]

    def run(self) -> None:
        """Запускает бесконечный цикл меню до команды выхода."""

        is_zero = False

        while not is_zero:
            print("\n" + "=" * 30)
            print("МЕНЮ:")
            print("1. Показать информацию о кораблях")
            print("2. Погрузить груз на корабль")
            print("3. Разгрузить корабль")
            print("4. Изменить название и тип корабля")
            print("0. Выход из программы")
            print("=" * 30)

            action = input("Выберите действие: ").strip()
            match action:
                case '1':
                    print("\n--- Корабль 1 ---")
                    print(self.ships[0].show())
                    print("\n--- Корабль 2 ---")
                    print(self.ships[1].show())

                case "2":
                    ship = self.choose_ship()
                    weight = int(input("Введите вес груза для погрузки: "))
                    ship.plus_load(weight)

                case "3":
                    ship = self.choose_ship()
                    weight = int(input("Введите вес груза для разгрузки: "))
                    ship.minus_load(weight)

                case "4":
                    ship = self.choose_ship()
                    new_name = input("Введите новое название: ")
                    new_type = input("Введите новый тип: ")
                    ship.set_name(new_name)
                    ship.set_type(new_type)
                    print("Данные обновлены")

                case "0":
                    print("Работа программы завершена.")
                    is_zero = True

                case _:
                    print("Неизвестная команда. Выберите пункт из меню.")


