import random
from datetime import datetime

def transaction_id():                               # Q7
    return "TXN" + str(random.randint(1000, 9999))

def receipt(name, action, amount, balance):         # Q6
    now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print(f"{transaction_id()} | {now} | {name} | {action} {amount} | Balance {balance}")