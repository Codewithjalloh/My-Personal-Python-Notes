"""
time — Monotonic clocks, sleep pauses, and Unix timestamps (seconds since epoch); lower-level than
datetime for “how long / wait” style tasks.
"""

import time

# 1. time and ctime
# Seconds since Unix epoch (float)
current_time_in_seconds = time.time()
# print(time.ctime(current_time_in_seconds))

# Human-readable string for a large timestamp (far future date on many systems)
print(time.ctime(23423423423))


# 2. sleep
# Record start time
start_time = time.time()
print('Start:', start_time)

# Pause execution for 3 seconds
time.sleep(3)

end_time = time.time()
print('Continue:', end_time)

# Elapsed wall-clock time between start and end
print('Time spent:', end_time - start_time)


# 3. Measure time
start_time = time.time()

# Build a huge list (memory and CPU heavy)
my_list = list(range(100_000_000))
print(my_list[1000000])

end_time = time.time()

# Seconds taken, rounded to 2 decimal places
print('Time spent:', round(end_time - start_time, 2))
