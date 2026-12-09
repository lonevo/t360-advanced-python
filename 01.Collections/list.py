# product1Name = "Green Tea"
# product2Name = "Black Tea"
# product3Name = "White Tea"
# print(product1Name)
# print(product2Name)
# print(product3Name)

productNames = ["Green Tea","Black Tea","White Tea"]
# print(productNames[0])
# print(productNames[1])
# print(productNames[2])
for product in productNames:
    print(product)

print("--------------------------")

myList = [31,67,56]

sum = 0

for item in myList:
    sum += item

#print(sum)

productNames[0] = "Red Tea"
productNames.append("Oolong Tea")
productNames.insert(1,"Herbal Tea") #beszúrás megadott indexre

for product in productNames:
    print(product)

print("--------------------------")

productNames.remove("Black Tea")
productNames.pop(1)

for product in productNames:
    print(product)

print("--------------------------")

