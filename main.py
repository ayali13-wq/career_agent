import json
from chat import chat_turn
from questions import questions, find_missing, build_json
from geocoding import find_home

required = ["home_city", "home_street", "home_house_number", "allowed_modes"]

conversation = ""
missing = list(questions)
print("Hi! Tell me about your commute.")

while missing:
    text = input("You: ")
    conversation += f"\nUser: {text}"
    turn = chat_turn(conversation, missing)
    conversation += f"\nAssistant: {turn.reply}"

    answers = turn.model_dump()
    missing = []
    for field in find_missing(answers):
        if field in required or field not in turn.skipped:
            missing.append(field)

    if missing:
        print(turn.reply)
    else:
        print("Thanks! I have everything I need.")

home = find_home(answers["home_city"], answers["home_street"], answers["home_house_number"])

if home is None:
    print("I couldn't find this address. Please check the street and city.")
else:
    if home["precision"] == "street":
        print("I found the street, but not the exact house number.")
    result = build_json(answers, home)
    print(json.dumps(result, indent=2))
