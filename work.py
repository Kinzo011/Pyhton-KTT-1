    #   Зданание 1
n = int(input("Введите чiсло N: "))
for i in range(1, n + 1):
    


    # Зданание 2
    n = int(input("Введите чiсло N: "))
while n >= 1:
    print(n)
    n -= 1



    #  Зданание 3
    for x in range(2, 21, 2):
    print(x)



    # Задание 4
    total_sum = 0
while True:
    number = int(input("Введите число (0 для выхода): "))
    if number == 0:
        break
    total_sum += number

print("Итоговая сумма:", total_sum)



    # Зданание 5


for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print()




    # Задание 6
    secret_number = 42
attempts = 0

while True:
    guess = int(input("Чо думаете?: "))
    attempts += 1
    
    if guess < secret_number:
        print("Больше")
    elif guess > secret_number:
        print("Меньше")
    else:
        print("Победа!")
        break

print(f"Кол-во папыток: {attempts}")




    #  Задание  7
text = input("Введите строку: ").lower()
vowels = "aeiouyаеёиоуыэюя"
count = 0

for char in text:
    if char in vowels:
        count += 1

print(f"Количество гласных: {count}")



    #  Задание 8
n = int(input("Ввiдите число N: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(f"Факториал {n} равен {factorial}")





    # Задание  9
numbers = [12, -5, 0, 44, 23]
max_value = numbers[0]

for num in numbers:
    if num > max_value:
        max_value = num

print(f"Максимальный элемент: {max_value}")




  


#    Задание 10
 
n = int(input("Введите кол-во чисел N: "))

a = 0
b = 1
count = 0

while count < n:
    print(a, end=" ")
    next_val = a + b
    a = b
    b = next_val
    count += 1
