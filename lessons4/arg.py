# import sys

# def main():
#     if len(sys.argv) > 1:
#         print(sys.argv[1])

# def main():
#     if len(sys.argv) > 1:
#         try:
#             number = int(sys.argv[1])
#             print(f"Отримано число: {number}")
#         except ValueError:
#             print("Помилка: потрібно передати саме ціле число!")


# if __name__ == "__main__":
#     main()

# ///////////////////////////////////////////////////////////

from calculations import salary_calculations

salary = 1000
bonus = 15

salary_with_bonus = salary_calculations.add_bonus(salary, bonus)

print(salary_with_bonus)