import logging
from datetime import datetime

logging.basicConfig(level=logging.DEBUG,
                    filename="Errors.log",
                    filemode="a",
                    format='%(asctime)s - %(levelname)s - %(message)s'
                    )


class Airport:
    def __init__(self, title, way, from_where, to_where):
        self.title = title
        self.time = datetime.now()
        self.way = way
        self.from_where = from_where
        self.to_where = to_where
        self.airport = []

    def __str__(self):
        return f"{self.title} | {self.from_where} → {self.to_where} | time: {self.time}"


class User(Airport):
    def __init__(self, title, way, from_where, to_where, money):
        super().__init__(title, way, from_where, to_where)
        self._money = money

    def safe_money(self):
        return self._money

    def add_money(self, amount):
        if amount > 0:
            self._money += amount
        else:
            logging.error("Amount must be positive")

    def ticket_prices(self):
        return {i: i * 200 for i in range(1, 11)}

    def buy_ticket(self, quantity):
        tickets = self.ticket_prices()

        if quantity not in tickets:
            return "No such ticket amount"

        price = tickets[quantity]

        if self._money >= price:
            self._money -= price
            return f"Bought {quantity} tickets. Paid: {price}. Remaining: {self.__money}"
        else:
            return "Not enough money"


def airport_system(user):
    while True:
        print("\nMenu")
        print("1. Add money")
        print("2. Buy ticket")
        print("3. Check wallet")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            amount = int(input("Add amount: "))
            user.add_money(amount)
            print(f"Money added. Now: {user.safe_money()}")

        elif choice == "2":
            quantity = int(input("How many tickets: "))
            result = user.buy_ticket(quantity)
            print(result)

        elif choice == "3":
            print(f"Your wallet: {user.safe_money()}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Wrong choice!")


page = User("AirCraft", 6, "Paris", "Tashkent", money=500)
airport_system(page)
