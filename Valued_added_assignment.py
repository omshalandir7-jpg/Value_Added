# Q1) Count Digit in a number

# def digitCounts(n):
#     return(len(str(n)))

# def main():
#     num=int(input("Enter the number:"))
#     print(f"{num} has {digitCounts(num)} digits")

# main()

#Q2) Count Odd Digits in a number

def countOddDigits(n):
    return sum(str(n).count(d) for d in '13579')

def main():
    num=int(input("Enter the number:"))
    print(f"{num} has {countOddDigits(num)} Odd Digits")

main()