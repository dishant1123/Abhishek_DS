import  pandas  as pd  
import numpy as np  
import  requests 
import  streamlit as st

st.title('Sales Data Analysis Chatbot')

st.write('upload  your sales dataset and ask questions')

uploaded_file = st.file_uploader(
            "Choose a file",
            type=['csv']    
            )

# read data set : 
if uploaded_file is not None:
    df =pd.read_csv(uploaded_file)
    
    df['Revenue'] =df['Quantity'] * df['Price']
    st.success("dataset uploaded successfully")
    
    # display data set : 
    st.subheader("dataset") 
    st.dataframe(df) 
    
    # summary  dataset : 
    summary =f"""
    total orders ={len(df)} 
    total revenue ={round(df['Revenue'].sum(),2)}
    total qty sold = {round(df['Quantity'].sum(),2)}
    
    product wise revenue : {df.groupby('Product')['Revenue'].sum()}
    city wise revenue : {df.groupby('City')['Revenue'].sum()}
    category wise revenue : {df.groupby('Category')['Revenue'].sum()}
    
    """
    
    # connect llm api  : 
    def ask_llm(question,summary):
        url = "https://localhost:11434/api/generate"
        
        prompt =f"""
        you are an expert in sales data analysis 
        
        answer questions using the  following sales data set information : 
        
        DATASET : {summary}

        Q : {question}
        
        give answer in simple  english. 
        
        do not invent figures. and  if information is not available in dataset , say "I don't know"
                
        """
        data ={
            "model" : "llama3.2" ,
            "prompt":prompt,
            "stream" :False
        }

        response =requests.post(url,json=data,timeout=120)
        
        response.raise_for_status()
        result = response.json()
        return result['response']
    
    # chat interface : 