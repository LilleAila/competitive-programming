import math
import sys

import pandas as pd

xs = pd.Series(map(int, sys.stdin.read().splitlines()))

print(math.prod(xs.value_counts().iloc[:3].index))
print(math.prod(xs.value_counts(ascending=True).iloc[:3].index))
