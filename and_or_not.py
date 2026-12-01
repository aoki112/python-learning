login = input("Логин: ")
password = input("Пароль: ")
blocked = input("Пользователь заблокирован? (да/нет): ")

if login == "vraux" and password == "python123" and blocked == "нет":
    print ("Доступ разрещен")
else:
    print ("Доступ запрещен")