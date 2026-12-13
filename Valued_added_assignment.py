# Q1) Count Digit in a number

# def digitCounts(n):
#     return(len(str(n)))

# def main():
#     num=int(input("Enter the number:"))
#     print(f"{num} has {digitCounts(num)} digits")

# main()

#Q2) Count Odd Digits in a number

# def countOddDigits(n):
#     return sum(str(n).count(d) for d in '13579')

# def main():
#     num=int(input("Enter the number:"))
#     print(f"{num} has {countOddDigits(num)} Odd Digits")

# main()

#Q3) Reverse an integer

# def rev(n):
#     rev=0
#     while n>0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     return rev

# def main():
#     num=int(input("Enter the number:"))
#     print(f"The Reverse of {num} is {rev(num)}")

# main()

def isPalindrome(n):
    return str(n)==str(n)[::-1]

def main():
    num=int(input("Enter the number:"))
    print(f"Is the number {num} palindrome:{isPalindrome(num)}")

main()