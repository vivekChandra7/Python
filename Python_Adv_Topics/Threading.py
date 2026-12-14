# Threading in Python
# Threading is a way to run multiple tasks at the same time (concurrently) inside a single program.
# A thread is a small unit of a program that can run independently alongside other threads.
# Normally code runs line by line (one task finishes, then the next starts). With threading, tasks can run together,
# which is useful when a task has to WAIT for something (like downloading a file, reading data, or time.sleep()).
# We use the built-in "threading" module to create and manage threads.


import threading
import time


# A simple function that we want to run in a thread
def make_tea():
    print("Putting the kettle on...")
    time.sleep(3)              # pretend boiling water takes 3 seconds
    print("Tea is ready!")


def toast_bread():
    print("Putting bread in the toaster...")
    time.sleep(2)              # pretend toasting takes 2 seconds
    print("Toast is ready!")


# Create two threads, each pointing to a function
t1 = threading.Thread(target=make_tea)
t2 = threading.Thread(target=toast_bread)

# Start both threads (they begin running at the same time)
t1.start()
t2.start()

# Wait for both threads to finish before moving on
t1.join()
t2.join()

print("Breakfast is served!")


# Without threading, making tea (3s) + toast (2s) would take 5 seconds (one after another).
# With threading they run together, so it finishes in about 3 seconds (the longest task).
