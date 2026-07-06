while True:
    print("1. Length")
    print("2. Temperature")
    print("3. Exit")
    print("4. Mass")
    print("5. Pressure")
    choice = input("Choose an option: ")

    if choice == "3":
        print("Good Bye!")
        break

    if choice == "2":
        try:
            temp = float(input("Enter a temperature: "))
        except ValueError:
            print("That's an invalid number, try again.")
            continue

        unit = input("Is it in C, F or K: ").upper()
        if unit == "C":
            fahrenheit = temp * 9 / 5 + 32
            kelvin = temp + 273.15
            print(f"{temp}C = {fahrenheit}F = {kelvin}K")
        elif unit == "F":
            celsius = (temp - 32) * 5 / 9
            kelvin = celsius + 273.15
            print(f"{temp}F = {celsius}C = {kelvin}K")
        elif unit == "K":
            celsius = temp - 273.15
            fahrenheit = celsius * 9 / 5 + 32
            print(f"{temp}K = {celsius}C = {fahrenheit}F")
        else:
            print("Try from unit C, F or K")

    if choice == "1":
        try:
            value = float(input("Enter a length: "))
        except ValueError:
            print("That's an invalid number, try again.")
            continue

        from_unit = input("From unit m, ft, or in: ").lower()
        to_unit = input("To unit m, ft, or in: ").lower()

        if from_unit == "m":
            metres = value
        elif from_unit == "ft":
            metres = value * 0.3048
        elif from_unit == "in":
            metres = value * 0.0254
        else:
            metres = None
            print("unknown unit - try m, ft, or in")

        if metres is not None:
            if to_unit == "m":
                result = metres
            elif to_unit == "ft":
                result = metres / 0.3048
            elif to_unit == "in":
                result = metres / 0.0254
            else:
                result = None
                print("unknown to-unit")

            if result is not None:
                print(f"{value}{from_unit} = {result}{to_unit}")

    if choice == "4":
        try:
            value = float(input("Enter mass: "))
        except ValueError:
            print("That's an invalid number, try again.")
            continue

        from_unit = input("From unit kg or lb: ").lower()
        to_unit = input("To unit kg or lb: ").lower()

        if from_unit == "kg":
            weight = value
        elif from_unit == "lb":
            weight = value * 0.45359
        else:
            weight = None
            print("unknown unit - try kg or lb")

        if weight is not None:
            if to_unit == "kg":
                result = weight
            elif to_unit == "lb":
                result = weight / 0.45359
            else:
                result = None
                print("unknown to-unit")

            if result is not None:
                print(f"{value}{from_unit} = {result}{to_unit}")

    if choice == "5":
        try:
            value = float(input("Enter the pressure: "))
        except ValueError:
            print("That's an invalid number, try again.")
            continue

        from_unit = input("From unit pa, psi, or bar: ").lower()
        to_unit = input("To unit pa, psi, or bar: ").lower()

        if from_unit == "pa":
            pressure = value
        elif from_unit == "bar":
            pressure = value * 100000
        elif from_unit == "psi":
            pressure = value * 6894.76
        else:
            pressure = None
            print("unknown unit - try pa, psi, or bar")

        if pressure is not None:
            if to_unit == "pa":
                result = pressure
            elif to_unit == "bar":
                result = pressure / 100000
            elif to_unit == "psi":
                result = pressure / 6894.76
            else:
                result = None
                print("unknown to-unit")

            if result is not None:
                print(f"{value}{from_unit} = {result}{to_unit}")