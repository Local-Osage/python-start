mobile = input()
home = input()
work = input()

phone = mobile or home or work or "Не указан"
print("Телефон для связи:", phone)