import api
data = api.get("")
for key in data:
    print(key)