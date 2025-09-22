import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()

lockmap = {0: lock_a, 1:lock_b}
namemap = {0: "Lock A", 1: "Lock B"}

def thread(i: int):
    j = (i+1)%2

    print(f"Thread {i}: Attempting to acquire {namemap[i]}.")
    lockmap[i].acquire()
    print(f"Thread {i}: Acquired {namemap[i]}.")
    time.sleep(1)

    print(f"Thread {i}: Attempting to acquire {namemap[j]}.")
    lockmap[j].acquire()
    print(f"Thread {i}: Acquired {namemap[j]}.")

    print(f"Thread {i}: All locks acquired.")
    lockmap[j].release()
    lockmap[i].release()
    print(f"Thread {i}: All locks released.")

t1 = threading.Thread(target=thread, args=(0,))
t2 = threading.Thread(target=thread, args=(1,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread: Program has completed")
