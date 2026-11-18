import  pandas as pd 
import  joblib 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

df =pd.read_csv('student_ML_api/student_data.csv')

# feature selection  : 
X=df[['study_hrs']]
y=df['marks']

# model 
model=LinearRegression()
model.fit(X,y)
print("model trained successfully")

# model  evaluation  : 
print("coefficient :",model.coef_)
print("intercept :",model.intercept_)
print("r2 score :",model.score(X,y))

# save model 
joblib.dump(model,'student_ML_api/student_model.pkl')
print("model saved successfully")

# test  prediction  : 

hrs = pd.DataFrame({
    "study_hrs" :[4.5]
})

prediction  = model.predict(hrs)
print("prediction :",round(prediction[0],2))