from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()


class Answers(BaseModel):
    home_city: str | None
    home_street: str | None
    home_house_number: str | None
    home_days_per_week: int | None
    required_arrival_time: str | None
    earliest_departure: str | None
    preferred_departure: str | None
    latest_departure: str | None
    allowed_modes: str | None
    max_driving_minutes: int | None
    max_transit_minutes: int | None
    max_transfers: int | None
    train_extra_minutes: int | None
    max_walking_minutes: int | None
    allow_scooter: bool | None
    allow_bicycle: bool | None


def extract_answers(text):
    client = genai.Client()
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"""Fill in the fields from the text. If something is not mentioned, return null. Do not guess.
Write all values in English. For home_street return only the street name, without the word street.
Write times as HH:MM. For allowed_modes use only: driving, transit, or driving and transit.
Text: {text}""",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Answers.model_json_schema(),
        },
    )
    return Answers.model_validate_json(response.output_text)


if __name__ == "__main__":
    print(extract_answers(input("Tell me about your commute: ")))
   