count = 3
while count > 0:
    count -= 1
    password = input("Введите пароль: ")

    if password == "python123":
        print ("Доступ разрешен.")
        break
    else:
       print (f"Неверно, осталось попыток: {count}")
else:
    print ("Ваш аккаунт заблокировано")
