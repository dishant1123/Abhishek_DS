"""

        GPT :                  BERT                           t5 
-->generative  pre trained    bidirectional encode            text to text transfer transformer 
transformer                  representation from  tranf     

-->    decoder only           encoder only                    encoder decoder
-->    text gene              text understanding              text to text trans 

-->   GPT 2 ,GPT3             BERT ,DistliBERT                T5,FLAN-T5    


"""
# GPT  model  : text generation  
# pip install transformer torch 


from transformers import pipeline
import pandas as pd

# Load GPT-2 model
generator = pipeline(
    "text-generation",
    model="gpt2"
)

# Read CSV file
df = pd.read_csv("LLM/customer_reviews.csv")

# Get first customer review
review = str(df["Review"][0])

# Create prompt
prompt = "Write a product description based on this customer review: " + review

# Generate description
result = generator(
    prompt,
    max_new_tokens=50,
    num_return_sequences=1,
    do_sample=True,
    temperature=0.7
)

# Print output
print("Customer Review:", review)

print("\nGenerated Product Description:")
print(result[0]["generated_text"])


"""
import pandas as pd
from transformers import pipeline

df = pd.read_csv("customer_reviews.csv")

summarizer = pipeline(
    "summarization",
    model="google-t5/t5-small"
)
review = '''
The product quality is excellent.
The delivery was very fast.
The packaging was also good.
The customer is very happy with this product.
'''

result = summarizer(
    review,
    max_length=100,
    min_length=30,
    do_sample=False
)

print(result[0]["summary_text"])

"""

#BERT model for sentiment  analysis  : 

df=pd.read_csv("customer_reviews.csv")

classifier =pipeline(
    "sentiment-analysis",
    model ="nlptown/bert-base-multilingual-uncased-sentiment"
)

review ="the  product quality is  excellent and  delivery was very fast."
result  =classifier(review)

df['BERT_Analysis'] =df['Review'].apply(lambda x:classifier(x)[0]['label'])

print(df[['Review','BERT_Analysis']])
