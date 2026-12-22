print("=== Конвертер валют ===")

while True:
    print("\n1. Рубли в доллары")
    print("2. Рубли в евро")
    print("3. Рубли в юани")
    print("4. Доллары в рубли")
    print("5. Евро в рубли")
    print("6. Юани в рубли")
    print("0. Выход")

    choice = input("Выберите операцию: ")

    if choice == "0":
        print("Программа завершена.")
        break

    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Неверная операция!")
        continue

    try:
        amount = float(input("Введите сумму: "))

        if amount < 0:
            print("Сумма не может быть отрицательной!")
            continue

        if choice == "1":
            print(f"Результат: {amount / 90:.2f} USD")
        elif choice == "2":
            print(f"Результат: {amount / 100:.2f} EUR")
        elif choice == "3":
            print(f"Результат: {amount / 12:.2f} CNY")
        elif choice == "4":
            print(f"Результат: {amount * 90:.2f} RUB")
        elif choice == "5":
            print(f"Результат: {amount * 100:.2f} RUB")
        elif choice == "6":
            print(f"Результат: {amount * 12:.2f} RUB")

    except ValueError:
        print("Введите корректное число!")