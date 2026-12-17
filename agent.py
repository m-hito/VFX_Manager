
import json
import os
import urllib.request
import urllib.error
from getpass import getpass

from generator import generate_vfx_combos


API_URL = "http://localhost:3001/v1/chat/completions"


def ask_freellmapi(user_prompt: str):
    api_key = os.environ.get("FREELLMAPI_API_KEY")

    if not api_key:
        api_key = getpass("Paste your FreeLLMAPI unified key: ")

    system = """
You are a Roblox VFX design assistant.

Convert the user's visual request into a JSON configuration.

Return ONLY valid JSON with these exact keys:
{
  "theme": "short_lowercase_theme_name",
  "colors": ["#RRGGBB", "#RRGGBB"],
  "count": 20
}

Rules:
- theme must contain only letters, numbers or underscores.
- colors must be valid 6-digit hex colors.
- count must be between 1 and 100.
- Choose colors that match the requested effect.
- Do not include markdown or explanations.
"""

    body = {
        "model": "auto",
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.3
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=90) as response:
            data = json.loads(response.read().decode("utf-8"))

        content = data["choices"][0]["message"]["content"]
        plan = json.loads(content)

        # Basic validation before passing the plan to the generator.
        if not isinstance(plan.get("colors"), list):
            raise ValueError("AI returned invalid colors.")

        if not 1 <= int(plan.get("count", 0)) <= 100:
            raise ValueError("AI returned an invalid count.")

        return plan

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"FreeLLMAPI HTTP {error.code}: {details}"
        ) from error


if __name__ == "__main__":
    prompt = input("\nDescribe the VFX you want: ")

    print("\nAsking the AI to design your VFX...")
    plan = ask_freellmapi(prompt)

    print("\nAI design:")
    print(json.dumps(plan, indent=2))

    print("\nGenerating presets...")
    result = generate_vfx_combos(**plan)

    print("\nFinished:")
    print(json.dumps(result, indent=2))
