from datetime import time
class Airport:
    def __init__(self,free_places,passengers,money=300):
        self.everything = {}
        self.fly_or_come = {'COMING':[],
                            'READY':[],
                            'FLING':[]}
        self.place = free_places
        self.__money = money
        self.passengers = passengers

    def safe_money(self):
        return self.__money
    def showinfo(self):
        pass
    def special_wallet(self):
        transfer = int(input("add money: "))
        if transfer == 0:
            return f"{transfer} is not valid"
        elif transfer > 0:
            self.safe_money += transfer
        else:
            return "try again"
        return self.safe_money

class AdminPanel(Airport):
    def __init__(self,free_places,time_to_come,change_or_stop,passengers):
        super().__init__(free_places,time_to_come,passengers)
        self.chang_or_stop = change_or_stop

class Plan(Airport):
    def __init__(self,free_places,time_to_come,passengers):
        super().__init__(free_places,time_to_come,passengers)
        self.ticket = []
    def purchase_ticket(self):
        print("""one ticket - 200$
two ticket - 400$
tree ticket - 500$""")
        quantity = int(input("how many ticket: "))
        take = input("can you pay for ticket: ")
        for sale in range(quantity):
            if take == 200:
                if self.safe_money() >= 200:
                    self.safe_money -= take
                    self.ticket.append(self.passengers)
                    print("you have buy")
                elif self.safe_money() < 200:
                    print("not enough money")
                    self.showinfo()
                else:
                    print("Wrong, try again")
    def showinfo(self):
        if  self.passengers > 0:
            print(self.fly_or_come)
        elif self.passengers not in self.ticket:
            print("you do not have ticket")
            taking = input("buy ticket yes/no: ")
            if taking == 'yes':
                self.purchase_ticket()
            else:
                pass

new = Plan(30,22,"Neo Anderson")
print(new.purchase_ticket())
