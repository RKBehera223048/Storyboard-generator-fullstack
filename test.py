while(True):
    try:
        number = 10 / 0  # This will cause a ZeroDivisionError
        print("This line will never run.")
    except ZeroDivisionError:
        print("Oops! You can't divide by zero.")

    print("The program is still running!")