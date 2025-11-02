from calc_func import do_addition, do_subtraction
 from area import calculate_area_rectangle
from multiply import do_multiply

def main():
    print("Welcome to the calculator App")
    print("""
          \nSelect the function from the given options
          1. Add
          2. Subtract
          3. Multiply
          4. Area
          """)
    
    user_input = input("Select the function")

    a = int(input("Value of A "))
    b = int(input("Value of B "))

    if user_input == '1':
        result = do_addition(a, b)
    elif user_input == '2':
        result = do_subtraction(a, b)
    elif user_input == '3': 
        result = do_multiply(a, b)  
    elif user_input == '4':
        result = calculate_area_rectangle(a, b)    

    print("Result:" , result)

if __name__ == "__main__":
    main()                
