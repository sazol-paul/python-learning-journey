# ===============================================
# Standard library
# ===============================================
"""
Python's Standard Library is a vast collection of
modules and packages that come bundled with Python,
providing a wide range of functionalities out of the
box. Here's an overview of some of the most commonly
used modules and packages in the Python Standard
Library.
"""

# ------------------------------------------------
# array
# ------------------------------------------------
import array
ary = array.array("i", [1, 2, 3, 4])
print(ary)
print(ary.typecode)


# ------------------------------------------------
# math
# ------------------------------------------------
import math
print(math.sqrt(25))
print(math.pi)
print(math.ceil(4.2))


# ------------------------------------------------
# Random
# ------------------------------------------------
import random
print(random.randint(1, 11))
print(random.choice(["apple", "banana", "cherry"]))
print(random.sample(range(1, 50), 5))


# ------------------------------------------------
# File and directory access
# ------------------------------------------------
import os
print(os.getcwd())

# exist_ok=True => folder already thakle error dibe na
os.makedirs("test_dir", exist_ok=True)


# ------------------------------------------------
# High level operation on files and collection of files
# ------------------------------------------------
# import shutil
# shutil.copyfile()


# ------------------------------------------------
# Data serialization (json)
# ------------------------------------------------
import json
data = {"name": "sazol", "age": 20}

json_str = json.dumps(data)
print(json_str)
print(type(json_str))

parsed_data = json.loads(json_str)
print(parsed_data)
print(type(parsed_data))

# readable output
print(json.dumps(data, indent=2))


# ------------------------------------------------
# csv
# ------------------------------------------------
import csv

# Write CSV file
with open("example.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "age"])
    writer.writerow(["sazol", 20])
    writer.writerow(["jhon", 25])

# Read CSV file
with open("example.csv", mode="r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


# ------------------------------------------------
# Datetime
# ------------------------------------------------
from datetime import datetime, timedelta

now = datetime.now()
print(now)

yesterday = now - timedelta(days=1)
print(yesterday)

# formatted date
print(now.strftime("%Y-%m-%d %H:%M:%S"))


# ------------------------------------------------
# time
# ------------------------------------------------
import time
print(time.time())
# time.sleep(2)   # script slow korbe, tai comment
print(time.time())


# ------------------------------------------------
# Regular expression
# ------------------------------------------------
import re

pattern = r'\d+'
text = "there are 123 apple 456"

match = re.search(pattern, text)
print(match.group())

# all matches
print(re.findall(pattern, text))

# replace digits
print(re.sub(pattern, "#", text))