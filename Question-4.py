import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import pandas as pd
a=pd.Series(eval(input()))
b=pd.Series(eval(input()))
print(f"Addition of two Series:\n{a+b}")
print("")
print(f"Subtraction of two Series:\n{a-b}")
