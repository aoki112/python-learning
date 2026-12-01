age = int(input("Сколько тебе лет?: "))

if age < 0:
    print ("Ошибка.");
elif age < 14:
    print ("Еще ребенок")
elif age <= 17:
    print ("Еще Подросток")
elif age <= 59: 
    print ("Еще Взрослый")
else: 
    print ("Пожилой человек")
