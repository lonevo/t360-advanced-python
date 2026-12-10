from Fish import Fish
from Plant import Plant
from Aquarium import Aquarium   

aquarium = Aquarium()
goldfish = Fish("goldfish",8)
clownfish = Fish("clownfish",6)
seaweed = Plant("seaweed",8)
kelp = Plant("kelp",7)

aquarium.add(goldfish)
aquarium.add(clownfish)
aquarium.add(seaweed)
aquarium.add(kelp)

#before feeding
aquarium.get_status()
aquarium.feed_all(50)
#after feeding
aquarium.get_status()