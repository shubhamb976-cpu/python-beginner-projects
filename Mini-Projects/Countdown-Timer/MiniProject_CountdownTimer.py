# Mini Project – Countdown Timer (with 1-second gap)
# Goal:
# Print a countdown before something "exciting" happens (like "Launching..." or "Happy New Year!").
# Concepts Used: for loop, range(), and the time module.
import time

count=int(input("Enter the countdown timer: "))

for exciting in range(count,0,-1):
    print(exciting)

    time.sleep(1)

print("Happy New Year")
