import  requests  

url = "http://127.0.0.1:5000/predict"

data = {"study_hrs":4.5}

# send  the  post  req : 
response = requests.post(url,json=data)

print("status code : ",response.status_code)

# print  prediction 
print(response.json())