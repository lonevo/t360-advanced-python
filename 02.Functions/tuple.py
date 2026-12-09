productNames = ("Green Tea","Black Tea","White Tea")

print(productNames[0])
#productNames[0] = "Red Tea"

grey = (120,120,120)

def intensify(color, factor=1.1):
    r,g,b = color
    return (min(int(r*factor),255),min(int(g*factor),255),min(int(b*factor),255))

print(intensify(grey))
print(intensify((100,150,200),factor=1.2))
print(intensify((100,150,200),1.5))