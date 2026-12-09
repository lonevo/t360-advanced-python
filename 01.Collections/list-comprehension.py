numbers = [1,2,3,4,5]

duplicateNumbers = []

for number in numbers:
    duplicateNumbers.append(number*2)

print(duplicateNumbers)

duplicateNumbersComprehension = [number * 2 for number in numbers]

print(duplicateNumbersComprehension)

duplicateNumbersComprehensionFilter = [number * 2 for number in numbers if number % 2 == 0]
print(duplicateNumbersComprehensionFilter)

