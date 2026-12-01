count = 3
while count > 0:
    password = input("Введите пароль: ")
    if password == "python123":
        print ("Доступ разрешеню")
        break
    else:
        count -= 1
        print(f"Осталось попыток: {count}")