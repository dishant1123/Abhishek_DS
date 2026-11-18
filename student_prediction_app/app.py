import  streamlit as st 
import  pandas as pd 
import  numpy as np

from sklearn.model_selection import  train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score,mean_absolute_error,mean_squared_error,r2_score

# page : 

st.set_page_config(
    page_title="student performance  prediction",
    page_icon="📊"
)

# application title  : 
st.title("student performance prediction")
st.write("predict  student examination marks using ML ")

# load  data set : 
df =pd.read_csv("student_performance.csv")
st.subheader("dataset preview")
st.dataframe(df.head(10))

# feature  selection  : 
X=df[["hours_studied","attendance","previous_score","assignments_completed"]]
y=df['final_score']

# split  : 
X_train,X_test,y_train,y_test=train_test_split(X,
                                               y,
                                               test_size=0.2,
                                               random_state=42)

# train  model : 
model=LinearRegression()
model.fit(X_train,y_train)

# evaluate  model :
y_pred = model.predict(X_test)
mae=mean_absolute_error(y_test,y_pred)
r2=r2_score(y_test,y_pred)

st.subheader("model performance")
st.write("mean absolute error : ",round(mae,2))
st.write("r2 score : ",round(r2,2))

# prediction  : 
st.subheader("predict student marks")

hours=st.number_input("hours studied",
                              min_value=0.0,
                              max_value=24.0,
                              value=5.0)

attendance=st.number_input("attendance percentage",
                            min_value=0,
                            max_value=100,
                            value=75)

previous=st.number_input("previous  examination score",
                               min_value=0,
                               max_value=100,
                               value=70)
assignments=st.number_input("assignments completed",
                               min_value=0,
                               max_value=10,
                               value=7)

if st.button("predict the  final score"):
    input_data=pd.DataFrame([[hours,attendance,previous,assignments]],
                            columns=["hours_studied",
                                     "attendance",
                                     "previous_score",
                                     "assignments_completed"])
    prediction=model.predict(input_data)
    
    st.success(f"the predicted final score is {prediction[0]}")
    
    if prediction[0]>=75:
        st.success("you will pass the exam with excellent  marks ")
    elif prediction[0]>=50:
        st.success("you will pass the exam with good marks")
    else:
        st.error("you will fail the exam")