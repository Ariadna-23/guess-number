import random

class GuessGame:
    def __init__(self):
        self.secret_number = random.randint(1, 20)
        self.attempts = 5
    def ask_number(self):
        while True:
            try:
                num = int(input("Введите число:"))
                if num >= 1 and num <= 20:
                    return num
                else:
                    print("Введите число от 1 до 20!")

            except ValueError:
                print("Ошибка! Введите число.")
    def check_number(self, num):
        if num < self.secret_number:
            print("Мое число больше")
            return False
        elif num > self.secret_number:
            print("Мое число меньше")
            return False
        else:
            print("Ты угадал!")
            return True

    def start(self):
        print("Я загадал число от 1 до 20.")
        print("У тебя 5 попыток.")

        for i in range(1, self.attempts + 1):
            print (f"Попытка {i}:")
            num = self.ask_number()

            if self.check_number(num):
                return

        print("Попытки закончились")
        print(f"Я загадал: {self.secret_number}")

game = GuessGame()
game.start()