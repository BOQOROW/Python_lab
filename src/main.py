# Import all three functions from utils.py
from utils import square, is_even, celsius_to_fahrenheit

def main():
    # Prompt the user for a number
    user_input = input("Enter a number: ")
    
    try:
        # Convert input to a float to handle numbers/decimals
        num = float(user_input)
        
        # 1. Print its square
        sq_result = square(num)
        print(f"The square of {num} is: {sq_result}")
        
        # 2. Print whether it is even or odd
        if num.is_integer():
            int_num = int(num)
            even_check = "even" if is_even(int_num) else "odd"
            print(f"The number {int_num} is {even_check}.")
        else:
            print(f"The number {num} is a decimal (cannot be classified as even or odd).")
            
        # 3. Print its equivalent in Fahrenheit
        fahr_result = celsius_to_fahrenheit(num)
        print(f"Treating {num}°C as Celsius, it is {fahr_result}°F.")
        
    except ValueError:
        print("Please enter a valid numeric value.")

if __name__ == "__main__":
    main()
