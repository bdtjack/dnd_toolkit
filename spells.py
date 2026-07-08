import api

spell_name = input("Enter a spell name: ")
formatted = spell_name.lower().replace(" ", "-")
spell_data = api.get(f"spells/{formatted}")
if spell_data is None:
    print("Spell not found.")
    exit()

def print_spell_info():
    print("=" * 28)
    print(spell_data["name"] + " (" + ", ".join([cls["name"] for cls in spell_data["classes"]]) + ")")
    print("=" * 28)
    print("Level     : " + str(spell_data["level"]))
    print("School    : " + spell_data["school"]["name"])
    print("Range     : " + spell_data["range"])
    print("Duration  : " + spell_data["duration"])
    print("Casting   : " + spell_data["casting_time"])
    print("Components: " + ", ".join(spell_data["components"]))
    print("Description: " + spell_data["desc"][0])

    if "damage" in spell_data:
        damage = spell_data["damage"]
        print("Damage    : " + damage["damage_type"]["name"])
        for level, dice in damage["damage_at_slot_level"].items():
            print(f"  At level {level}: {dice}")
    else:
        print("Damage    : N/A")

    print("=" * 28)

print_spell_info().