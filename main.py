from datetime import date
name = input("Your name:")
print(f"Hello {name}", date.today())

from utils import add, subtract

print(add(5, 3))
print(subtract(5, 3))