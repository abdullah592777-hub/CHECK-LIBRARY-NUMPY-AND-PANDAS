import numpy as np
king=np.array([[1,2,3],[4,5,6],[7,8,9]])
queen=np.array([[10,11,12],[13,14,15],[16,17,18]])
result=np.dot(king,queen)/np.linalg.norm(queen)+np.linalg.norm(king)
print(result)
