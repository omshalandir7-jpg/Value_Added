class Shopping:
    def __init__(self,price):
        self.price=price

    def __add__(self, other):
        return (self.price+other.price)

apple=Shopping(50)
banana=Shopping(100)
print(f"Total bill:{apple+banana}")