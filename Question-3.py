import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import pandas as pd
d1={
    'key1':['K0','K0','K1','K2'],
    'key2':['K0','K1','K0','K1'],
    'P':['P0','P1','P2','P3'],
    'Q':['Q0','Q1','Q2','Q3']
}
d2={
    'key1':['K0','K1','K1','K2'],
    'key2':['K0','K0','K0','K0'],
    'R':['R0','R1','R2','R3'],
    'S':['S0','S1','S2','S3']
}
a=pd.DataFrame(d1)
print(f"Original DataFrames:\n{a}")
print("--------------------")
b=pd.DataFrame(d2)
print(b)
print("")
print(f"Merged Data (keys from data1):\n{pd.merge(a,b,on=['key1','key2'],how='left')}")
print("")
print(f"Merged Data (keys from data2):\n{pd.merge(b,a,on=['key1','key2'],how='left')}" )
