try:
    x = int(input())
    v = 10/x
except ZeroDivisionError:
    print("Division by zero is not allowed.")  
except ValueError:
    print("Invalid input. Please enter a valid integer.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("Execution completed.")
