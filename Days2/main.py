# coundown
import time
# Step1 : get user input for coundown start
counter = input("entre un nombre a counpter")
# step2: verification of counter
while(isinstance(counter,(int))):
    print(f"value{counter}  is not number")
    counter = input("entre un nombre a counpter")

# count using a while loop
print("\n--- Countdown Begins ---")
counter = int(counter)
while counter > 0:
    print(counter)
    time.sleep(1)
    counter -=1
print("countdown completed ! happy new year")
