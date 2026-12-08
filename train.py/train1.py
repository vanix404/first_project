import json
import os

trip = {'destination':'Praga','days':7,'daily_allowance':50,'tickets':[{'title':'gold_htl','price':500},{'title':'bronze_htl','price':250}]}




#---------------------------------------------------------------------------------------------------------------------------------------------
#Примечание: в современных версиях Python вместо os.path часто используют более удобный модуль pathlib, где та же задача решается короче: Path(__file__).parent / 'trip.json'.
#---------------------------------------------------------------------------------------------------------------------------------------------




try:
    script_dir = os.path.dirname(os.path.abspath(__file__)) #Конструкция с __file__ гарантирует, что программа всегда найдёт trip.json рядом с собой, независимо от того, как вы её запустили.

    file_path = os.path.join(script_dir, 'trip.json')

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(trip,f,ensure_ascii=False,indent=4)

    with open(file_path,'r',encoding='utf-8') as file:    #В open('trip.json', 'r') лучше передавать переменную file_path, которую вы уже собрали выше,
                                                            #иначе Python будет искать файл в текущей рабочей директории терминала, а не рядом со скриптом.
        documents = json.load(file)

    result = (documents['days'] * documents['daily_allowance'])  + sum(ticket['price'] for ticket in documents['tickets'])
    print(f'Цена всей поездки в фунтах:{result}')

    max_price = max(documents['tickets'],key = lambda item:item['price'])
    print(f'Макс цена:{max_price}')

except FileNotFoundError:    #Исключение json.JSONDecodeError срабатывает, когда файл есть, но внутри него сломан синтаксис JSON (например, забыли запятую)
    print('Такого файла нет!')
