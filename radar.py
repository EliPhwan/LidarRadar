import matplotlib.pyplot as plt
import math

angles = list(range(181))
distances = []

for i in angles:
    distance = 200
    if i >= 60 and i <= 80:
        distance = 80
    distances.append(distance)
    print(i, distance)

radians = []
for j in angles:
    converted = math.radians(j)
    radians.append(converted)
    ax = plt.subplot(projection="polar")
plt.scatter(radians, distances)
plt.show()



