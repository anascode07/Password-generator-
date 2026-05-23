import random

length = int(input("Enter length: "))

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$>&*"

password = ""

for i in range(length):
    password = password + random.choice(chars)

print("Password:", password)
