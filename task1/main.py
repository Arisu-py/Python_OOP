from ship import Ship
from menu import Menu


def main() -> None:
    first = Ship(name='Первый', displacement=200, ship_type='грустный')
    second = Ship()

    print(first.show())
    print('-----------------------')
    print(second.show())
    print('-----------------------')

    second.set_name('New name')
    second.set_type('Aquamarine')

    print(second.show())

    menu = Menu(first, second)
    menu.run()


main()