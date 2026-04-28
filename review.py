import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def review_code(code):
    with open("prompts/secure_review.txt") as f:
        prompt_template = f.read()

    prompt = f"{prompt_template}\n\nCode:\n{code}"

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    return response.json()["response"]

def main():
    with open("sample_code/vulnerable_app.py") as f:
        code = f.read()

    result = review_code(code)

    with open("output/report.txt", "w") as f:
        f.write(result)

    print("Review complete. Check output/report.txt")

if __name__ == "__main__":
    main()
