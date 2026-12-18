import serial
import matplotlib.pyplot as plt
import math

ser = serial.Serial("/dev/cu.usbmodemE83DC1E640182", 115200, timeout=1)

angles = []
distances = []
ax = plt.subplot(projection="polar")

while True:
    line = ser.readline().decode(errors="ignore").strip()
    
    if line != "":
        l = line.split(",")
        angle = int(l[0])
        distance = int(l[1])

        angles.append(angle)
        distances.append(distance)
        if angle == 180:
            radians = []
            for j in angles:
                converted = math.radians(j)
                radians.append(converted)
            ax.clear()
            ax.scatter(radians, distances)
            plt.pause(0.01)
            angles.clear()
            distances.clear()



