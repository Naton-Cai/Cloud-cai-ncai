import requests
import random


urllist = []
for i in range(33,34):
    response = requests.get("https://api.open5e.com/v1/magicitems/?format=json&page="+str(i))
    if response.status_code == 200:
        urllist.append(response.json()["results"])
    else:
        print(f"Error: {response.status_code}")
    
print("finished generating")
for response in urllist:
    item = random.choice(response)
    print(item["name"],item["desc"],item["rarity"], item["type"])
    match item["rarity"]:
        case "Common":
            gold = random.randrange(50,100)
        case "uncommon":
            gold = random.randrange(101,500)
        case "Rare":
            gold = random.randrange(501,5000)
        case "very rare":
            gold = random.randrange(5001,50000)
        case "legendary":
            gold = random.randrange(50000,100000)
        case _:
            gold = 0
    
    print(item["rarity"], gold)