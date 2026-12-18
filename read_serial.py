import serial

ser = serial.Serial("/dev/cu.usbmodemE83DC1E640182", 115200, timeout=1)

angles = []
distances = []

while True:
    line = ser.readline().decode(errors="ignore").strip()
    
    if line != "":
        l = line.split(",")
        angle = int(l[0])
        distance = int(l[1])

        angles.append(angle)
        distances.append(distance)
        if angle == 180:
            print(len(angles))
            angles.clear()
            distances.clear()



