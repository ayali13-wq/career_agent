from google import genai
from extract import Answers
from questions import questions


class ChatTurn(Answers):
    skipped: list[str]
    reply: str


RULES = """You are a warm, friendly assistant who helps the user describe their commute to work.

First, fill in the fields from the whole conversation. If something was not mentioned, return null. Do not guess.
Write the field values in English. For home_street return only the street name, without the word street.
Write times as HH:MM. For allowed_modes use only: driving, transit, or driving and transit.

In skipped, list the names of the missing topics that the user said they do not know or do not want to answer.

Then write reply:
- Always write in the reply language given at the end, even if the user's last message is in another language.
- Ask about the first one or two missing topics below that the user has not answered yet.
- Do not repeat or summarize what the user said. You may start with a word or two, such as "Great" or "Thanks", but vary it and often skip it.
- Keep it to two or three short sentences. Do not mention field names.
- Skip driving questions if the user does not drive, and public transport questions if the user does not use it.
- Do not ask again about skipped topics.
- Never say that everything is complete while a topic is still unanswered.
"""


def find_language(conversation):
    first_message = conversation.strip().split("\n")[0]
    for letter in first_message:
        if "\u05d0" <= letter <= "\u05ea":  # Hebrew letters
            return "Hebrew"
    return "English"


def chat_turn(conversation, missing):
    topics = "\n".join(f"- {field}: {questions[field]}" for field in missing)
    language = find_language(conversation)
    client = genai.Client()
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"{RULES}\nMissing topics:\n{topics}\n\nConversation:\n{conversation}\n\nReply language: {language}",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": ChatTurn.model_json_schema(),
        },
    )
    return ChatTurn.model_validate_json(response.output_text)


if __name__ == "__main__":
    text = input("You: ")
    turn = chat_turn(f"User: {text}", list(questions))
    print(turn.reply)