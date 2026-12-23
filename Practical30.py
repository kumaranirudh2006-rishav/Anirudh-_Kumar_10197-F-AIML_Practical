# Develop a rule based 
# using F1 Score 
from sklearn.metrics import precision_score, recall_score, f1_score


ac = [1, 1, 0, 0, 1]

pr = []


md = [25000, 21000, 9000, 10000, 90000]

# Rule-based classification
for i in md:
    if i > 20000:
        pr.append(1)
    else:
        pr.append(0)

print("Actual:", ac)
print("Predicted:", pr)

print("Precision:", precision_score(ac, pr))
print("Recall:", recall_score(ac, pr))
print("F1 Score:", f1_score(ac, pr))