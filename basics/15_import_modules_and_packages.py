# ==============================================
# Import Modules and Packages
# ==============================================

"""
In Python, modules and packages help organize and
reuse code. Here is a comprehensive guide on how to
import built-in, third-party, and custom modules.
"""

# 1. Importing a whole built-in module
import math

print(math.sqrt(16))
print(math.factorial(5))

# 2. Importing specific functions and variables
from math import sqrt, pi

print(sqrt(25))
print(sqrt(64))
print(pi)

# 3. Importing everything from a module (avoid in large projects)
from math import *

print(sqrt(4))
print(pi)

# 4. Importing a third-party package with an alias
import numpy as np

print(np.array([1, 2, 3, 4]))

# 5. Working with file paths using pathlib
from pathlib import Path

current_path = Path(".")
print(current_path.resolve())

# 6. Dynamic module importing using importlib
import importlib

random_module = importlib.import_module("random")
print(random_module.randint(1, 10))

# 7. Importing a custom module (example)
# Create a 'maths.py' file in the same directory with an addition(a, b) function:
"""
import maths

print(maths.addition(2, 3))
"""
