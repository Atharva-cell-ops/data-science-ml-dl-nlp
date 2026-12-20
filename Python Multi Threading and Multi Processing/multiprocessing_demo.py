import multiprocessing
import time


def square_number():
    for i in range(5):
        time.sleep(1)
        print(f"Square: {i * i}")


def cube():
    for i in range(6):
        time.sleep(1.3)
        print(f"Cube: {i * i * i}")


if __name__ == "__main__":
    p1 = multiprocessing.Process(target=square_number)
    p2 = multiprocessing.Process(target=cube)

    start = time.time()
    p1.start()
    p2.start()

    p1.join()
    p2.join()

    finished_time = time.time() - start
    print(f"Finished in {finished_time:.2f}s")
