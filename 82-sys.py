"""
sys — Interaction with the Python interpreter: argv command-line args, exit(), stdin/stdout paths,
implementation limits, and version info.
"""

import sys

# argv[0] is script name; rest are CLI arguments
print(sys.argv)
# Named tuple of version components
print(sys.version_info)
# Full version string
print(sys.version)

# Require at least script + 2 args (username, password)
if len(sys.argv) < 3:
    raise IOError("You must provide username and password!")

# username = sys.argv[1]
# password = sys.argv[2]
# print(username, password)

# Skip script name into _, then two positional args
_, username, password = sys.argv
print(username, password)
