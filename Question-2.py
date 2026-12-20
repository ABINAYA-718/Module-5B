import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
a=np.array(eval(input()))
b=a.reshape(4,3)
print(b)
print(np.sum(b[:,2]))
