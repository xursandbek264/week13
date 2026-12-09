import json



member = {
    "name": "Thor",
    "age": 1500,
    "weapons": ["Mjolnir", "Stormbreaker"],
    "worthy": True,
    "phone": None,
}



with open("member.json", "w") as f:
    json.dump(member, f, indent=2)