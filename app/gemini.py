import requests
import time
import logging
import sys


def logtofile(message, level="info"):

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    if level == "info":
        logging.info(message)

    elif level == "warning":
        logging.warning(message)

    elif level == "error":
        logging.error(message)


def ask_gemini_with_fallback(prompt: str, api_key: str) -> str:

    models = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite"
    ]

    headers = {
        "Content-Type": "application/json"
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    max_retries = 3

    for model in models:

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"

        for attempt in range(max_retries):

            try:

                response = requests.post(
                    url,
                    headers=headers,
                    json=payload,
                    timeout=30
                )

                print("STATUS:", response.status_code)

                if response.status_code == 200:

                    data = response.json()

                    text = data["candidates"][0]["content"]["parts"][0]["text"]

                    return text

                elif response.status_code in [429, 403]:

                    logtofile(
                        f"{model} quota vai API key problēma",
                        "warning"
                    )

                    break

                elif response.status_code >= 500:

                    logtofile(
                        f"{model} servera kļūda {response.status_code}, mēģinu vēlreiz...",
                        "warning"
                    )

                    time.sleep(2)

                    continue

                else:

                    logtofile(
                        f"Kļūda {response.status_code}: {response.text}",
                        "error"
                    )

                    break

            except requests.exceptions.RequestException as e:

                logtofile(
                    f"Tīkla kļūda: {e}",
                    "error"
                )

                time.sleep(2)

                continue

    return "Radās kļūda (visi modeļi neizdevās)"