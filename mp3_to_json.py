import whisper
import json
import os
model=whisper.load_model("base")

audios = os.listdir("audios")
for audio in audios:
    #print(audio)

    if not audio.endswith(".mp3"):
        continue

    parts = audio.split("_")

    # number
    number = parts[0].replace(".mp3", "")

    # title
    if len(parts) > 1:
        title = "_".join(parts[1:]).replace(".mp3", "")
    else:
        title = number

    #  remove " _ " and clean
    title = title.replace("_", " ").strip()

    # print in same line
    print(f"{number} {title}")
    result = model.transcribe(audio=f"audios/{audio}",language="hi",task="translate",word_timestamps=False)
    #result = model.transcribe(audio=f"audios/short.mp3",language="hi",task="translate",word_timestamps=False)

    chunks=[]
    for segment in result["segments"]:
        chunks.append( {"number": number ,"title": title,"start": segment["start"],"end": segment["end"],"text": segment["text"]})


    


    chunks_with_metadata={"chunks":chunks,"text": result["text"]}



    
    with open(f"jsons/{audio}.json","w") as f:
     json.dump(chunks_with_metadata,f)
    



#with open(f"jsons/{audio}.json","w") as f:
    #json.dump(chunks_with_metadata,f)