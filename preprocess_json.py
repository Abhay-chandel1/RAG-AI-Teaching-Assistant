import requests
import json
import os
import pandas as pd
import numpy as np
import joblib
from sklearn.metrics.pairwise import cosine_similarity
def create_embedding(text_lists):
    r=requests.post("http://localhost:11434/api/embed",json={"model": "bge-m3","input": text_lists })
                                                                
                                                        

    embedding= r.json()["embeddings"]
    return embedding
    



jsons=os.listdir("jsons") # lit all the jsons
my_dict=[]
chunk_id=0
for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
      
      content=json.load(f)


    print(f"Creating embeddings for {json_file}")  


    embeddings=create_embedding([c["text"] for c in content["chunks"]])  

      
    for i, chunk in  enumerate(content["chunks"]):
        print(chunk)
        chunk["chunk_id"]=chunk_id
        chunk["embedding"]=embeddings[i]
        chunk_id+=1
        my_dict.append(chunk)
        #print(chunk)





    #break    

#print(my_dict)
df=pd.DataFrame.from_records(my_dict)
# Save this Dataframe 
joblib.dump(df,"embeddings.joblib")
#print(df)
#incomming_query= input(" Ask a question: ")

#question_embedding=create_embedding([incomming_query])[0]

#print(np.vstack(df["embedding"].values))
#print(np.vstack(df["embedding"].shape))

# find similarities of question_embeddings with other embeddings
#similarities=cosine_similarity(np.vstack(df["embedding"]),[question_embedding]).flatten()
#print(similarities)
#top_results=3
#max_indx=similarities.argsort()[::-1][0:top_results]
#print(max_indx)
#new_df=df.loc[max_indx]
#print(new_df[["title","number","text"]])
