import random
import time
from threading import Thread

choice = None
seconds = 10
num = random.randint(1,2)


def game():
    try:
        for i in range(seconds):

            print(str(seconds - i) + " seconds remain")
            time.sleep(1)

            if choice == num:
                print("Congratulations! Bomb defused")
                break
            
            elif choice != num:
                continue
                        
        else:
            print('Booooooooom!!! Game over!!')
    except ValueError:
        print("Noooo")
    

Thread(target=game).start()
choice = int(input('You have one attempt and 10 seconds to defuse the bomb. Press to select: 1-Green wire or 2-Red wire:\n'))



