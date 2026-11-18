from flask import Flask, request,jsonify
import  pandas as pd 
import  joblib

# create  flask  application  : 
app =Flask(__name__)

# load  model : 
model = joblib.load("student_ML_api/student_model.pkl")

# home api : 

@app.route("/",methods=["GET"])
def home():
    return jsonify({"message":"welcome to student prediction api"})

# prediction api : 

@app.route("/predict",methods=["POST"])
def predict():
    try :
        data=request.get_json()
        if not data or "study_hrs" not in data :
            return jsonify({"error" : "please provide study_hrs in json format"}),400
            
        study_hrs =float(data["study_hrs"])
        
        if study_hrs < 0 or study_hrs > 10 :
            return jsonify({"error" : "please provide study_hrs between 0 and 10"}),400

        # convert  dataframe : 
        input_data =pd.DataFrame({
            "study_hrs" :[study_hrs]
        })
        
        # predict  marks :
        prediction  = model.predict(input_data)
        
        return jsonify({
            "study_hrs" : study_hrs,
            "marks" : float(prediction[0])})
        
    except (TypeError,ValueError) as e :
        return jsonify({"error" : "please enter the valid  number value"}),400


# run flask  app : 

if __name__ == "__main__":
    app.run(debug=True)