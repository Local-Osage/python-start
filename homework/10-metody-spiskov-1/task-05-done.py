main_schedule = ["Математика", "Физика", "История"]
extra = input()

draft = main_schedule.copy()
draft.append(extra)

print("Основное:", main_schedule)
print("Черновик:", draft)