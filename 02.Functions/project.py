#Task 1
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(even_or_odd(23))
print(even_or_odd(42))

#Task 2

def basic_operations(operand1, operation, operand2):
    match operation:
        case "+":
            return (operand1 + operand2)
        case "-":
            return (operand1 - operand2)
        case "*":
            return (operand1 * operand2)
        case "/":
            return (operand1 / operand2)
#alternatív megoldás
operator = "*"
op1 = 3
op2 = 4

print(eval(f"{op1} {operator} {op2}"))

print(basic_operations(1,"+",2))
print(basic_operations(10,"-",4))
print(basic_operations(3,"*",3))
print(basic_operations(4,"/",2))

#Task 3

def total_points(*results):
    total = 0
    for result in results:
        print(result)
        round = result.split(":")
        if round[0] > round[1]:
            total += 3
        elif round[0] == round[1]:
            total += 1
    return total

print("Total points: "+str(total_points("3:1","2:2","0:4")))

#Task 4

def largest_number(a, b, c):
    results = [
        a + b + c,
        a * b * c,
        (a + b) * c,
        a * (b + c),
        a + b * c,
        a * b + c,
        (a + c) * b
    ]

    return max(results)

print(largest_number(2, 3, 4))   # 24
print(largest_number(5, 2, 1))   # 15

#Task 5 

def index(Numbers,n):
    if n >= len(Numbers):
        return -1
    else:
        return pow(Numbers[n],n)

numbers = [1,2,3,4,5]
print(index(numbers,6))

def index2(numbers, n):
    try:
        return pow(numbers[n],n)
    except IndexError:
        return -1

print(index2(numbers,6))