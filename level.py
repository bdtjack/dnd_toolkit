import api

level = input ("Enter a spell level (0-9): ")
if not level.isdigit() or int(level) < 0 or int(level) > 9:
    print("Invalid level. Please enter a number between 0 and 9.")
    exit()
level_data = api.get(f"spells?level={level}")["results"]
for spell in level_data:
    print(spell["name"])