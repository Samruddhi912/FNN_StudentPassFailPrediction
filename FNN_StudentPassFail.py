from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

#[Exp,Edu Score, Skill rating, certification]
X=[
    [1,40,30],
    [2,50,35],
    [3,60,40],
    [4,65,50],
    [5,70,55],
    [6,75,65],
    [7,80,70],
    [2,45,25],
    [1,35,20],
    [3,55,45],
    [4,68,52],
    [5,72,58],
    [6,72,58],
    [7,85,75]
]

#Salary output
Y=[0,0,0,1,1,1,1,0,1,0,0,1,1,1]

X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.3,random_state=42)

#Scaling
scaler=StandardScaler()
X_train=scaler.fit_transform(X_train)
X_test=scaler.transform(X_test)

#FNN Model-1

model=MLPClassifier(
    hidden_layer_sizes=(5,),
    activation='relu',
    solver='adam',
    max_iter=1000,
    random_state=42
)

#Train model
model.fit(X_train,Y_train)

#Pred
pred=model.predict(X_test)

#Accuracy
print("Accuracy: ",accuracy_score(Y_test,pred))

#Testing

new_student=[[5,75,60]]
new_student_scaled=scaler.transform(new_student)

pred=model.predict(new_student_scaled)

if pred[0]==1:
    print("Prediction is new student: PASS")

else:
    print("Prediction is new student: FAIL")