nick = input()
city = input()
phone = input()
email = input()

print("Ник:", nick or "Аноним")
print("Город:", city or "Не указан")
print("Контакт:", phone or email or"Нет контактов")