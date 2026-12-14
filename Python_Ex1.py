class Shop:
    def __init__(self,price,quantity):
        self.price=price
        self.quantity=quantity
        self.total=self.price*self.quantity

    def __add__(self, other):
        return self.total+other.total

A=Shop(50,2)
B=Shop(70,3)
print(f"Total Bill:{A+B}")
