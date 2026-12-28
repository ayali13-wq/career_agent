
questions = {
    "home_city": "Which city do you live in? (in English, for example Tel Aviv)",
    "home_street": "What street do you live on? (name only, in English, for example Dizengoff)",
    "home_house_number": "What is your house number?",
    "home_days_per_week": "How many days a week do you want to work from home? (0-5)",
    "required_arrival_time": "What time do you need to arrive at work? (for example 09:00)",
    "earliest_departure": "What is the earliest time you can leave home? (for example 06:30)",
    "preferred_departure": "What time would you prefer to leave home? (for example 07:30)",
    "latest_departure": "What is the latest time you can leave home? (for example 08:30)",
    "allowed_modes": "How can you travel to work? (type: driving, transit, or driving and transit)",    
    "max_driving_minutes": "What is the longest drive you would accept, one way, in minutes?",
    "max_transit_minutes": "What is the longest public transport trip you would accept, one way, in minutes?",
    "max_transfers": "What is the maximum number of transfers between buses or trains?",
    "train_extra_minutes": "How many extra minutes would you accept if the trip is by train?",
    "max_walking_minutes": "What is the longest walk you would accept, one way, in minutes?",
    "allow_scooter": "Would you use a scooter for part of the way? (yes/no)",
    "allow_bicycle": "Would you use a bicycle for part of the way? (yes/no)",
}

transit_fields = ["max_transit_minutes", "max_transfers", "train_extra_minutes"]


def ask_missing(answers):
    for field in questions:
        if field == "max_driving_minutes" and "driving" not in answers["allowed_modes"]:
            continue
        if field in transit_fields and "transit" not in answers["allowed_modes"]:
            continue
        if answers[field] is None:
            answers[field] = input(questions[field] + " ")
    return answers

preference_fields = [
    "preferred_departure",
    "earliest_departure",
    "latest_departure",
    "max_driving_minutes",
    "max_transit_minutes",
    "max_transfers",
    "max_walking_minutes",
    "allow_scooter",
    "allow_bicycle",
    "train_extra_minutes",
]


def build_json(answers, home):
    preferences = {}
    for field in preference_fields:
        preferences[field] = answers[field]
    preferences["allowed_modes"] = answers["allowed_modes"].split(" and ")

    return {
        "origin": {"lat": home["lat"], "lon": home["lon"]},
        "precision": home["precision"],
        "home_days_per_week": answers["home_days_per_week"],
        "required_arrival_time": answers["required_arrival_time"],
        "preferences": preferences,
    }