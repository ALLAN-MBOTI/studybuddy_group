import requests


def get_answer(context, question):
    API_URL = "https://api-inference.huggingface.co/models/deepset/roberta-base-squad2"
    headers = {"Authorization": f"Bearer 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"}

    payload = {
        "inputs": {
            "question": question,
            "context": context
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()
