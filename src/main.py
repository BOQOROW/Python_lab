from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name_input = input("Enter your name for a greeting: ")
    print(greet(name_input))
    print("-" * 40)

    user_input = input("Enter a number: ")
    try:
        num = float(user_input)
        print(f"The square of {num} is: {square(num)}")
        
        if num.is_integer():
            even_check = "even" if is_even(int(num)) else "odd"
            print(f"The number {int(num)} is {even_check}.")
        else:
            print(f"The number {num} is a decimal.")
            
        print(f"Treating {num}°C as Celsius, it is {celsius_to_fahrenheit(num)}°F.")
    except ValueError:
        print("Please enter a valid numeric value.")

if __name__ == "__main__":
    main()
