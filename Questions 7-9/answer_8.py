import random

def generate_and_convert():

    binary_no = [str(random.randint(0, 1)) for _ in range(4)]
    
    
    binary_string = "".join(binary_no)
    
    base_10_no = int(binary_string, 2)
    
    print(f"Generated 4-digit binary number: {binary_string}")
    print(f"Converted to Base 10 (Decimal): {base_10_no}")

generate_and_convert()

"""Ouput:
Generated 4-digit binary number: 1001
Converted to Base 10 (Decimal): 9


Generated 4-digit binary number: 1110
Converted to Base 10 (Decimal): 14

"""