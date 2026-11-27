import random
num=random.randint(1,50)

guess=0
print("-------< GUESS   A  NUMBER  BETWEEN  1 TO 50 >-----")
print("\n")
while guess!=num:
    guess=int(input("TUMHARA  GUESS  :  "))
    
    if guess>num:
        print("THORA   NECHA   SOCHOO  ")
    if guess<num:
        print("THORA  UPPER   SOCHOO")
    if guess ==num:
        print("MUBAREK HO NUMBER MIL GYA")
print("NUMBER  THA     :  ", num)

import random
num = random.randint(1, 50)

guess = 0
print("-------< GUESS A NUMBER BETWEEN 1 TO 50 >-----")
print("\n")

while guess != num:
    try:
        guess = int(input("TUMHARA GUESS : "))
    except ValueError:
        print("Sirf number likho, jaise 25")
        continue

    if guess > num:
        print("THORA NECHA SOCHOO")
    elif guess < num:
        print("THORA UPPER SOCHOO")
    else:
        print("MUBAREK HO NUMBER MIL GYA")

print("NUMBER THA : ", num)