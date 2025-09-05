import pandas as pd
s = pd.Series([10,20,30],index = ['a','b','c'])
print(s)

s = pd.Series([10,20,30,40,50],index = ['a','b','c','d','e'])
print(s)

#2-Dimension data structure in panda

data = {"Name":['Yash','Harsh'],'Age':[18,19]}
df = pd.DataFrame(data)
print(df)

data = {"Name":['a','b','c'],   #Name,age,score are columns i want
        'Age':[18,19,20],
        "Score":[20,40,60]}
df = pd.DataFrame(data)
print(df)

#Creating dataframe from many dictionaries

data = [{'a':2,'b':5},{'a':6,'b':8}]
df = pd.DataFrame(data)

print(df)