from datetime import date
name = input("Your name:")
print(f"Hello {name}", date.today())

from utils import add, subtract, multiply, divide

print(add(5, 3))
print(subtract(5, 3))
print(multiply(5, 3))
print(divide(5, 0))