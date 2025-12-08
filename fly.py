# from datetime import time
# import random
import logging

logging.basicConfig(level=logging.DEBUG,
                    filename="Errors.log",
                    filemode="a",
                    format='%(asctime)s - %(levelname)s - %(message)s'
                    )


class Airport:
    def __init__(self, title, time, way, from_where, to_where, ):
        self.title = title
        self.time = time
        self.way = way
        self.from_where = from_where
        self.to_where = to_where
        self.airport = []

    def __str__(self):
        return f"title {self.title}, time {self.time}, from {self.from_where} to {self.to_where}"


class User(Airport):
    def __init__(self, title, time, way, from_where, to_where, money):
        super().__init__(title, time, way, from_where, to_where)
        self.__money = money
    def safe_money(self):
        return self.__money
    def wallet(self):
        ticket = {1:200,2:400,3:600,4:800,5:1000}
        quantity =
        amount = int(input(f"will you: "))

page = Airport("AirCraft", "10:00", 3, "Paris", "Tashkent")
print(page)
