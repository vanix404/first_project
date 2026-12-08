import json


data_base = {'Users':[]}
user1 = {'login':'','password':''}

login1 = input('Введите ваш логин: ')
password1 = input('Введите ваш пароль: ')

user1['login'] = login1
user1['password'] = password1

data_base['Users'].append(user1)
with open('1122.json', 'w', encoding='utf-8') as file:
    json.dump(data_base, file, ensure_ascii=False, indent=4)

print(data_base)

# 2. Передаём открытый 'file' в json.load() без 's'
with open('1122.json', 'r', encoding='utf-8') as file:
    doc = json.load(file)

print(doc)
