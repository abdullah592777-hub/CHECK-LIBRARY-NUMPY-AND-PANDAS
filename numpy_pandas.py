import numpy as np
import pandas as pd
data=np.array([[1,2,3],[4,5,6],[7,8,9]])
df=pd.DataFrame(data,columns=['A','B','C'])
print(df)
RESULT={
    "ID":[1,2,3,4,5,6,7,8,9,10],
    "Name":["Alice","Bob","Charlie","David","Eva","Frank","Grace","Hannah","Ian","Jack"],
    "Age":[25,30,35,40,45,50,55,60,65,70],
    "MARKS":[85,90,95,80,75,70,65,60,55,50],
    "GRADE":["A","A","A","B","B","C","C","D","D","F"]
}
df=pd.DataFrame(RESULT)
print(df)
company=pd.DataFrame({"name":["ali","umar","sana","anas"],
                     "rank":["manager","CEO","supervisor","shif head"],
                     "salary":[125000,1000000,70000,60000]})
company["city"]=["Lahore","Lahore","Lahore","Lahore"]
print(company)
company["experience"]=["6 year","5 year","2 year","1 year"]
print(company)
values=np.array([1,2,3,4,5])
mean=np.mean(values)
print("the mean of values array is :",mean)
values2=np.array([1,2,3,4,5])
variance=np.var(values2)
print("the variance of values array is :",variance)
values3=np.array([1,2,3,4,5])
standarDeviation=np.std(values3)
print("the standard deviation of values array is :",standarDeviation)
values4=np.array([1,2,3,4,5])
sumOftotal=np.sum(values4)
print("the total sum  of values array is :",sumOftotal)
values5=np.array([1,2,3,4,5])
sumByNumber=np.sum(values + 2)
print("the sum  of values array by 1 is :",sumByNumber)