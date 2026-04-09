import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
#from read_chunks import create_embedding
import numpy as np
import joblib
import requests

def create_embedding(text_lists):
    r=requests.post("http://localhost:11434/api/embed",json={"model": "bge-m3","input": text_lists })
                                                                
                                                        

    embedding= r.json()["embeddings"]
    return embedding

def inference(prompt,model):
     r=requests.post("http://localhost:11434/api/generate",json={"model": "llama3.2","prompt": prompt,"stream":False })
     response=r.json()
     print(response)
     return response
                                                                
                                       


df=joblib.load("embeddings.joblib")

 
incomming_query= input(" Ask a question: ")

question_embedding=create_embedding([incomming_query])[0]

#print(np.vstack(df["embedding"].values))
#print(np.vstack(df["embedding"].shape))

# find similarities of question_embeddings with other embeddings
similarities=cosine_similarity(np.vstack(df["embedding"]),[question_embedding]).flatten()
#print(similarities)
top_results=30
max_indx=similarities.argsort()[::-1][0:top_results]
#print(max_indx)
new_df=df.loc[max_indx]
#print(new_df[["title","number","text"]])
prompt=f''' i am teaching jee advanced subjecs,here are vedio subtitle chunks containing vedio title , vedio number , stat time in seconds ,end time in seconds
,the text at that time :

{new_df[["title","number","text","start","end"]].to_json(orient="records")} # gives list of dictionary
-------------------------------------
"{incomming_query}"
user asked this question related to the vedio chunks, you have to answer in a human way(dont mention the above format,its just for you) where and how much content 
is taught where in which vedio (in which vedio and what timestamp) and guide the user to go that particular vedio,
if user ask unrelated question,tell him that you can only answer questions related to the course
'''
with open("prompt.txt","w") as f:
    f.write(prompt)

response=inference(prompt,"llama3.2")["response"]
print(response)
  
with open("response.txt","w") as f:
    f.write(response)
#for index , item in new_df.iterrows():
    #print(index,item["title"],item["number"],item["text"],item["start"],item["end"])
