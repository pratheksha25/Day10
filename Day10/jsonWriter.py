import json
data={
    "name":"Pratheksha",
    "training":"python with DS"
}

with open("Day10/jsonData.json",'w') as f:
    json.dump(data,f,indent=2)