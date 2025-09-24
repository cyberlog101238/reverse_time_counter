import time

Real_time = time.time()

while True:
    Real_time_string = time.ctime(Real_time)
    print(Real_time_string)
    Real_time -= 1
    time.sleep(1)

