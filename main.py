from pathlib import Path
from datetime import datetime
import requests
 
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:0.5b"
OUTPUT_DIR = Path("generated_outputs")
from pathlib import Path
from datetime import datetime
import requests
 
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:0.5b"
OUTPUT_DIR = Path("generated_outputs")
OUTPUT_DIR.mkdir(exist_ok=True)
 
TASKS = {
    "1": {
        "name": "Article Generation",
        "instruction": "Write a short educational article about this topic. Use clear headings."
    },
    "2": {
        "name": "Email Generation",
        "instruction": "Write a concise, professional email based on this requirement."
    },
    "3": {
        "name": "Code Generation",
        "instruction": "Write Python code for this requirement. Include a brief explanation and example."
    },
    "4": {
        "name": "Product Description",
        "instruction": "Write an attractive but fact-based product description. Do not invent specifications."
    },
    "5": {
        "name": "Concept Explanation",
        "instruction": "Explain this concept in beginner-friendly language and include a simple example."
    }
}
 
 
def display_menu():
    print("\\n" + "=" * 45)
    print("GENERATIVE AI CONTENT ASSISTANT")
    print("=" * 45)
    for key, task in TASKS.items():
        print(f"{key}. {task['name']}")
    print("0. Exit")
 
 
def generate_content(instruction, requirement):
    prompt = (
        f"{instruction}\\n\\n"
        f"User requirement: {requirement}\\n"
        "Give a clear and useful response."
    )
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.7, "num_predict": 400}
    }
 
    response = requests.post(
        OLLAMA_URL, json=payload, timeout=180
    )
    response.raise_for_status()
    data = response.json()
    generated_text = data.get("response", "").strip()
 
    if not generated_text:
        raise ValueError("The model returned an empty response.")
    return generated_text
 
 
def save_content(task_name, requirement, content):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    filepath = OUTPUT_DIR / f"output_{timestamp}.txt"
 
    with filepath.open("w", encoding="utf-8") as file:
        file.write(f"Task: {task_name}\\n")
        file.write(f"Requirement: {requirement}\\n")
        file.write("=" * 55 + "\\n\\n")
        file.write(content)
 
    return filepath
 
 
def main():
    print("Local Generative AI Assistant")
    print("Model:", MODEL_NAME)
 
    while True:
        display_menu()
        choice = input("Select an option: ").strip()
 
        if choice == "0":
            print("Goodbye!")
            break
 
        if choice not in TASKS:
            print("Invalid option. Please select 0 to 5.")
            continue
 
        task = TASKS[choice]
        requirement = input("Enter your requirement: ").strip()
 
        if not requirement:
            print("Please enter a requirement.")
            continue
 
        try:
            print("\\nGenerating content...")
            output = generate_content(
                task["instruction"], requirement
            )
            print("\\nGENERATED OUTPUT\\n")
            print(output)
 
            saved_file = save_content(
                task["name"], requirement, output
            )
            print("\\nSaved to:", saved_file)
 
        except requests.exceptions.ConnectionError:
            print("Could not connect. Make sure Ollama is running.")
        except requests.exceptions.Timeout:
            print("Request timed out. Wait and try again.")
        except requests.exceptions.RequestException as error:
            print("Ollama API error:", error)
        except ValueError as error:
            print("Response error:", error)
 
 
if __name__ == "__main__":
    main()
