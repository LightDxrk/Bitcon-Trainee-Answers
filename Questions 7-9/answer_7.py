def search(arr, wanted,index=0):
        if index >= len(arr):
            return "Failed to find"
        else:
            if arr[index]==wanted:
                return f"Found at index {index}"
            else:
                return search(arr,wanted,index+1)
            
array = [1,2,46,7,33,2]
try:
    user_input = int(input("Give me a number    "))
except ValueError:
    print("You didnt input a number")
print(search(array,user_input))

"""
Output:
Give me a number    33
Found at index 4
"""
"""
Output(Other Scenario):
Give me a number    4
Failed to find
"""