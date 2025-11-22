import random
import string


# 1.
print("1:", random.randint(1, 6))


# 2.
print("2:", random.randint(1000, 9999))


# 3.
lst = ["olma", "banan", "gilos", "shaftoli", "anjir"]
print("3:", random.sample(lst, 2))


# 4.
num = random.randint(0, 100)
print("4-son:", num)
print("4:", "juft" if num % 2 == 0 else "toq")


# 5.
letters = ''.join(random.choice(string.ascii_letters) for _ in range(10))
print("5:", letters)


# 6.
num2 = random.randint(1, 100)
print("6-son:", num2)
print("6:", "katta" if num2 > 50 else "kichik yoki teng")


# 7.
print("7:", random.choice(["heads", "tails"]))


# 8.
num3 = random.randint(1, 20)
print("8-son:", num3)
print("8:", "ha" if num3 % 3 == 0 else "yo'q")
