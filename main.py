a = 56
b = 12

print("PART 1 - SWAP WITHOUT A THIRD VARIABLE")
print("Before swapping:")
print("a =", a)
print("b =", b)    
a = a + b
b = a - b
a = a - b
print("After swapping:")
print("a =", a)
print("b =", b)

print("PART 2 - SWAP USING A THIRD VARIABLE USING XOR")

x = 45
y = 18

print("Before XOR swapping:")
print("x =", x)
print("y =", y)
x ^= y
y ^= x
x ^= y
print("After XOR swapping:")
print("x =", x)
print("y =", y)

print("PART 3 - DOUBLING A NUMBER USING LEFT SHIFT")
number = 3
print("Original number:", number)
print(number, "<< 1 =", number << 1)
print(number, "<< 2 =", number << 2)
print(number, "<< 3 =", number << 3)
print(number, "<< 4 =", number << 4)

print("Each left shift multiplies the number by 2.")

print("PART 4 - XOR for sign detection")
num1 = -10
num2 = 5

print("num1 =", num1)
print("num2 =", num2)

if (num1 ^ num2) < 0:
    print("The numbers have opposite signs.")
else:
    print("The numbers have the same sign.")

print("PART 5 - DIVIDE WITHOUT /")

dividend = 20
divisor = 4

quotient = 0
remaining = dividend

while remaining >= divisor:
    remaining -= divisor
    quotient += 1

print("Dividend:", dividend)
print("Divisor:", divisor)
print("Quotient:", quotient)
print("Remainder:", remaining)

print("================================")
print("BITWISE SWAP CHALLENGE SUMMARY")
print("================================")
print("Swap without third variable uses addition and subtraction.")
print("XOR swap uses the ^ operator to swap values.")
print("Left shift doubles a number.")
print("XOR can help detect different signs.")
print("Division can be done using repeated subtraction.")
print("================================")