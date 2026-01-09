seconds = int (input("Введіть  кількість секунд від початку  дня:"))
total_day = 24 * 60 * 60
left = total_day - seconds

hours = left // 3600
minutes = (left  % 3600) // 60
secs = left % 60

print("До опівночі залишилось:")
print(hours,"годин", minutes, "хвилин", secs, "секунд")

'''
usd =  float (input("Введіть суму в долларах "))
currency =  input("Обери  валюту (EUR, GBR, UAH)")
rate = float (input("Введіть  курс цієї валюти  до доллара: "))

result = usd * rate

print ("Сума  в", currency, ":", result)





a = int(input ( "Введи перше число:" ))
b = int(input ( "Введи друге число:" ))
if a > b:
    print("Найбільше число:", a )
else:
     print("Найменше число:", b )



num = int (input("Введіть число: "))

if num % 7 == 0:
    print((num, "Number is multiple 7"))
else:
    print(num, "Number is not multiple 7")

num  = int(input("Введіть число:"))

if num % 2 == 0:
    print(num,"Even number")
else:
    print(num,"Odd  number")


# Користовач вводить число. Дізнайтесь чи це число входить у діапозонів від 10 до 2

number1 = float (input ('Введіть перше число:'))
number2 = float (input ('Введіть друге число:'))
operation = input ("Введіть оператор (+, -,*,/): ")

if operation == '+':
   print(f'{number1} + {number2} = {number1 + number2}')
elif operation == '-':
    print(f'{number1} - {number2} = {number1 - number2}')
elif operation == '*':
    print(f'{number1} * {number2} = {number1 * number2}')
elif operation == '/':
    if number2 == 0:
        print('на нуль ділити не можна ')
    else:
        print(f'{number1} / {number2} = {number1 / number2}')

# number = int(input ("Введіть ціле число:"))

# if number >= 10 and number <= 20:
#     print(f"{number} входить  ціле число ")
# else:
#     print(f"{number} не входити у діапазон від 10 до 20")
          









print(f"True and False = {True and False}")
print(f"False ana True = {False and True}")
print(f"False and False = {False and False}")
print(f"True and True = {True and True}")

print(f"True or True = {True or True}")
print(f"False or True = {False or True}")
print(f"True or False = {True and False}")
print(f"False and False = {False or False}")

print(f'not False = {not False }')
print(f"True and False = {not True}")

print(bool (0))
print(bool (0.0))
print(bool (''))
print(bool (4))
print(bool (10.5))
print(bool ('hello'))

name = None
print(bool (name))


temperature = int( input("Яка зараз темпаратура на вулиці? ") )

if temperature < 0:
  print('Вдягаємо термобілизну')
  print('Вдягвємо светр та теплі штани')
  print('Вдягаємо зимову шубу')
  print('Вдягаємо рукавиці')
  print('Вдягаємо зимову шапку')
elif ( (temperature > 0) and (temperature < 15) ):
    print('Вдягаємо куртку')
    print('ВДЯГАЄМО ШАПКУ')
print('Виходимо на вулицю')

print()

number=int (input("Введідіть ціле число:"))


print(f'{number}> 10? {number > 10}')
print(f'{number}< 10? {number < 10}')
print(f'{number}>= 10? {number >= 10}')
print(f'{number}<= 10? {number <= 10}')
print(f'{number}== 10? {number == 10}')
print(f'{number} != 10? {number != 10}')






PI=3.14
#int-цілі числа 
# адщфе -дробові 
# str  - текст

can_pinguins_swim = True 
can_pinguins_fly = False

print(f'пінгвіни можуть плавати: {can_pinguins_swim}')
print(f'пінгвіни можуть літати: {can_pinguins_fly}')
print(type (can_pinguins_fly))
print(type(can_pinguins_swim))
'''