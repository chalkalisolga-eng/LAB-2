hours = int(input( "введіть години" ))
rate = int(input( "введіть ставку"))

# Для понаднормової роботи
overtime_limit = 40
overtime_multiplier = 1.5

if hours <= overtime_limit:
    # Якщо не перевищив ліміт
    total_pay = hours * rate
else:
    # 1. Розрахунок 40 годин
    regular_hours_pay = overtime_limit * rate
    
    # 2. Розрахунок понаднормових годин
    overtime_hours = hours - overtime_limit
    overtime_rate = rate * overtime_multiplier
    overtime_pay = overtime_hours * overtime_rate
    
    # 3. Загальна оплата
    total_pay = regular_hours_pay + overtime_pay

# Виводимо результат
print(f"{total_pay:.2f}")