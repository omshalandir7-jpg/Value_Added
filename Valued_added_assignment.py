# Q1) Count Digit in a number

def digitCounts(n):
    return(len(str(n)))

def main():
    num=int(input("Enter the number:"))
    print(f"{num} has {digitCounts(num)} digits")

main()