import random

Password = int(input("Enter password length: "))

CapitalLettersAllowed = "ABCDEFGHIJKLMNOPQRSTUVWXTZ"
SmallLettersAllowed = "abcdefghijklmnopqrstuvwxyz"
NumbersAllowed = "0123456789"

CharactersAllowed = CapitalLettersAllowed + SmallLettersAllowed + NumbersAllowed + "#@&"

password = ""

for i in range(Password):
    password = password + random.choice(CharactersAllowed)

print(password)