print("1. binary to decimal")
print("2. binary to octal")
print("3. binary to hexadecimal")
print("4. decimal to binary")
print("5. decimal to octal")
print("6. decimal to hexadecimal")
print("7. octal to binary")
print("8. octal to decimal")
print("9. octal to hexadecimal")
print("10. hexadecimal to binary")
print("11. hexadecimal to octal")
print("12. hexadecimal to decimal")
c=int(input("Enter c : "))

n=input("Enter n : ")

match c:
    case 1:
        print("Decimal : ",int(n,2))
    case 2:
        print("Octal : ",oct(int(n,2)))
    case 3:
        print("Hexadecimal : ",hex(int(n,2)))
    case 4:
        print("Binary : ",bin(int(n,10)))
    case 5:
        print("Octal : ",oct(int(n,10)))
    case 6:
        print("Hexadecimal : ",hex(int(n,10)))
    case 7:
        print("Binary : ",bin(int(n,8)))
    case 8:
        print("Decimal : ",int(n,8))
    case 9:
        print("Hexadecimal : ",hex(int(n,8)))
    case 10:
        print("Binary : ",bin(int(n,16)))
    case 11:
        print("Octal : ",oct(int(n,16)))
    case 12:
        print("Decimal : ",int(n,16))
    case _:
        print("Invalid choice")