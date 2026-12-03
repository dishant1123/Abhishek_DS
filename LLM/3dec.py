import pandas  as pd 
import  requests 

df =pd.read_csv("LLM/customer_reviews.csv")
print(df.head()) 

# connect  ollama  : 
url ="http://localhost:11434/api/generate"

for i ,j in df.iterrows():
    
    review = j['Review']
    
    prompt =f"""
        you are a customer  feedback analyst .
        analysis the following customer review   : 
        
        Review : {review}
        provide : 
        1. Sentiment (Positive , Negative , Neutral )
        2. Main feedback 
        3. Business improvement suggestion
        
        keep the answer in short and simple 
        
    """
    data ={
        "model" : "llama3.2",
        "prompt": prompt,
        "stream" :False
    }
    response = requests.post(url ,json=data)
    result = response.json()
    
    print("------------------------------------------------------------")
    print("Customer id", j['Customer_ID'])
    print("Product :", j['Product'])
    print("Review", j['Review'])
    
    print("LLM analysis : ")
    print(result['response'])