#Ермолович
b = 67
while b == 67:
    try:
        number1 = int(input("Введите первое число"))
        number2 = int(input("Введите второе число"))
        choice = input("Введите действие")
    except ValueError:
        print("неправильно введен текст")
    def add():
        sum = number1 + number2
        print(sum)
    def delete():
        sum = number1 - number2
        print(sum)
    def smart():
        sum = number1 * number2
        print(sum)
    def division():
        sum = number1 / number2
        print(sum)
    if choice == "+":
        add()
    elif choice == "-":
        delete()
    elif choice == "*":
        smart()
    elif choice == "/":
        if number2 == 0:
            print("ощибка")
        else:
            division()