
print ('Привет, добро пожаловать в игру "Быки и Коровы"')
import random
a = str(random.randint(1000,9999))
#print(a,'Для проверки кода')

def game(a,s):
    b = 0
    c = 0
    s = str(s)

    for i in range(len(a)):
        if s[i] == a[i]:
            b += 1
        elif s[i] in a:
            c += 1
    return b, c

while True:
    try:
        s = int(input('Введите четырехзначное число: '))
        if s < 1000 or s > 9999:
            print('Ошибка, введите четырехзначное число')
            continue
        b, c = game(a, s) 
        if b == 4:
            print('Поздравляю с победой')
            break 
        else:
            print(f"Быки: {b}, Коровы: {c}")
    except ValueError:
        print('Ошибка! Введите целое число.')