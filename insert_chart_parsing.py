import json

file = "/Volumes/My_Space/Work/Github/malaria-larviciding/data/InsetChart.json"

with open(file, 'r') as f:
  data = json.load(f)

eir = sum(data['Channels']['Daily EIR']['Data'][-365:])

print(eir)