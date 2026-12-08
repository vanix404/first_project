# Правильный паттерн: по умолчанию ставить None — знакомый по прошлому уроку приём, — а реальный список создавать внутри:
# class Student:
#     def __init__(self, name, grades=None):
#         self.name = name
#         if grades is None:
#             grades = []
#         self.grades = grades
#
# s1 = Student("Анна")
# s1.grades.append(5)
# print(s1.grades)
# [5] - то что вывелось
# s2 = Student("Иван")
# print(s2.grades)
# [] - то что вывелось
# Теперь каждый объект получает свой собственный пустой список.
#  Тот же приём работает для словарей, множеств и любых других изменяемых значений.



#Пример вложенного декоратора(выполняет код определенное кол-во раз)


def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(times):
                result = func(*args, **kwargs)

            return result
        return wrapper
    return decorator
@repeat(3)
def say_hello():
    print("Hello!")
print(say_hello())





#Вот крутой декоратор
def admin_only(func):

    def wrapper(*args,**kwargs):
        user = args[0]
        if user["role"] == 'admin':
            result = func(*args,**kwargs)
            return result
        elif user["role"] != 'admin':
            print("Ошибка: Доступ запрещен")
            return None
    return wrapper
@admin_only
def delete_post(user, post_id):
    print(f"Пост {post_id} успешно удален!")
    return True
admin = {"name": "Ivan", "role": "admin"}
guest = {"name": "Petr", "role": "user"}
print(delete_post(admin, 100))
print(delete_post(guest, 101))
