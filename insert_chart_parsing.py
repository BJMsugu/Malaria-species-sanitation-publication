import json

file = "/Users/betweljohn/Downloads/output/InsetChart.json"

with open(file, 'r') as f:
  data = json.load(f)

eir = sum(data['Channels']['Daily EIR']['Data'][-365:])

print(eir)