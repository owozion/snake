input1 = input('enter a number')
input2 = input('enter another number')

# convert the strings returned by input to integers
int_input1 = int(input1)
int_input2 = int(input2)

# The best data type for calculation is float as such:
# int_input1 = float(input1)
# int_input2 = float(input2)

# Do your Math
# add_num = print(f" {int_input1} {+} {int_input2}")
add_num = int_input1 + int_input2
sub_num = int_input1 - int_input2
mul_num = int_input1 * int_input2
div_num = int_input1 / int_input2
modul_num = int_input1 % int_input2

# 4. Display the results
print("\n--- Final Results ---")
print(f"Addition =  {add_num}")
print(f"Subtraction = {sub_num}")
print(f"Multipy = {mul_num}")
print(f"Division = {div_num}")
print(f"Modulus = {modul_num}")

uppercase