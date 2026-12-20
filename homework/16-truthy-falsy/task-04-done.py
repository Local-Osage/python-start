name = input()
email = input()

if not name:
    print("Имя не указано")

if not email:
    print("Email не указан")

if name and email:
    print("Форма заполнена")