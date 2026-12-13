import time
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print(f"Took {end - start:.2f} seconds")
    return wrapper


@timer
def slow_task():
    time.sleep(2)
    print("Finished work!")


slow_task()

