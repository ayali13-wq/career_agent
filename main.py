import json
from extract import extract_answers
from questions import ask_missing, build_json
from geocoding import find_home

text = input("Tell me about yourself: ")
answers = extract_answers(text).model_dump()
answers = ask_missing(answers)


home = find_home(answers["home_city"], answers["home_street"], answers["home_house_number"])

if home is None:
    print("I couldn't find this address. Please check the street and city.")
else:
    if home["precision"] == "street":
        print("I found the street, but not the exact house number.")
    result = build_json(answers, home)
    print(json.dumps(result, indent=2))
   