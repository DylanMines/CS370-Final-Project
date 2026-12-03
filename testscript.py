# Trig 14
# Echo 14

from time import sleep
from gpiozero import DistanceSensor

dist_sensor = DistanceSensor(echo=15, trigger=14, max_distance = 3)

print("Press CTRL-C to exit.\n")
while True:
    print("Distance sensor read %.1f cm." % (dist_sensor.distance * 100))
    sleep(1)