
#Задача по нахождению варианта
second_name = input('Введите фамилию... ')

count = 0

for i in second_name:
    if i in 'аеёиоуыэюя':
        count += 1

print((count * 15) % 17)



#решение задачи с ИИ(DeepSeek), прислал фото задания, уверенность 70%
def sum_by_category(data):
    result = {}

    for category, amount in data:
        result[category] = result.get(category, 0) + amount
    return result

lst_1 = [("телефоны",100), ("компьютеры", 200),  ("ноутбуки", 300)]

print(sum_by_category(lst_1))


#Самостоятельное решение задачи

lst = [("телефоны",100), ("компьютеры", 200),  ("ноутбуки", 300)]

slovar = {}

for i in lst:
    slovar[i[0]] = i[-1]

print(slovar)
