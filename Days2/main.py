# coundown
import time
# Step1 : get user input for coundown start
counter = input("entre un nombre a counpter ")
timer   = input("entre votre temps d'intervale ")
# step2: verification of counter
while(isinstance(counter,(int))):
    print(f"value{counter}  is not number")
    counter = input("entre un nombre a counpter")

# count using a while loop
print("\n--- Countdown Begins ---")
counter = int(counter)
midle = counter // 2

while counter > 0:
    if(midle == counter):
     print('\n nous avons depasser le moitier du temps')
    print(counter)
    time.sleep(int(timer))

    counter -=1
print("countdown completed ! happy new year")
