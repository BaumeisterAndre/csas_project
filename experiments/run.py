import json
from csas.core import csas_score

with open('datasets/sample.json') as f:
    data = json.load(f)

results = []

for repo in data:
    score = csas_score(repo['coupling'], repo['complexity'], repo['exposure'])
    results.append((repo['name'], score))

print('CSAS RESULTS:')
for r in results:
    print(r)
