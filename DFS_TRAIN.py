# #Спроси себя: задача про «вычислить и вернуть» или про «показать по порядку»?
#
# Вычислить (сумма, факториал, степень) → return
#
# Показать (отсчёт, обход дерева, перестановки) → print + return в базе
#-------- О РЕКУРСИИ ---------

# import os

# def recursive_find(current_dir, target_file):
#
#     try:
#         for word in os.listdir(current_dir):
#
#             full_path = os.path.join(current_dir,word)
#
#             if os.path.isfile(full_path) and word == target_file:
#                 return f'вот путь до вашего файла:{full_path}'
#             elif os.path.isdir(full_path):
#                 result = recursive_find(full_path, target_file)
#
#                 if result:
#                     return result
#     except PermissionError:
#         return None
#
#
#     return None
#
# start_folder = "C:\\Users\\User\\Documents"  # Для Windows (или "/home/user" для Linux/macOS)
# file_to_find = "report.pdf"
#
# found_path = recursive_find(start_folder, file_to_find)
#
# if found_path:
#     print(f"Файл найден! Полный путь: {found_path}")
# else:
#     print("Файл не найден.")


import os

def find_all(current_dir,target_file):
    found = []
    try:
        for item in os.listdir(current_dir):

            full_path = os.path.join(current_dir,item)

            if os.path.isfile(full_path) and item == target_file:
                found.append(full_path) 
            elif os.path.isdir(full_path):
                found += find_all(full_path, target_file)
    except (PermissionError,FileNotFoundError):
        pass
    return found

start_folder = "C:\\Users\\User\\Downloads"  # Для Windows (или "/home/user" для Linux/macOS)
file_to_find = "rea11dme.txt.txt"

paths = find_all(start_folder, file_to_find)
print(f'Нашлось файлов: {len(paths)}')
for p in paths:
    print(p)
