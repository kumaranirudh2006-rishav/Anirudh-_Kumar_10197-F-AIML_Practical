#                      /////////////////////////// Practical-25/////////////////////////////
from sklearn.naive_bayes import GaussianNB
import pandas as pd
import math

data = {
    'hours': [2, 3, 4, 5, 6],
    'result': ['fail', 'fail', 'pass', 'pass', 'pass']
}

df = pd.DataFrame(data)
print(df)

x = df[['hours']]
y = df['result']

model = GaussianNB()
model.fit(x, y)

h = float(input("How many hrs? "))

nh = pd.DataFrame([[h]], columns=['hours'])

pred = model.predict(nh)
prob = model.predict_proba(nh)

print("Predicted Value:", pred[0])
print("Probability:", prob[0] * 100)
