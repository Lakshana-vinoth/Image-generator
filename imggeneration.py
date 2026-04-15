import requests
prompt=" artistic visualization of ocean microplastic distribution across the Pacific gyre."
url="https://image.pollinations.ai/prompt/"+requests.utils.quote(prompt)  #requests.utils- url that is generated for the prompt 
img=requests.get(url).content
with open("c.png","wb") as f:  #wb-write binary 
    f.write(img)