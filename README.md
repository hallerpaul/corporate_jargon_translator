# Corporate Jargon Translator

Ever feel like your inbox is a game of "Buzzword Bingo"? This Python tool cuts through the "synergy" and "blue-sky thinking" to tell you what is actually being said. 

Using the **Gemini 2.5 Flash** model and an external BS generator API, this script translates complex corporate speak into plain, honest English.

---

### Features

* **Manual Translation:** Input your own "circling back" or "low-hanging fruit" for an immediate reality check.
* **Random Discovery:** Fetch random corporate jargon from an external API to practice your decoding skills.
* **AI-Powered:** Leverages Large Language Models to provide context-aware, simplified translations.

---

### Project Architecture

The script follows a simple request-response flow to handle both user input and automated jargon fetching:

---

### Prerequisites

* **Python 3.9+**
* A **Google Gemini API Key** (Get one at [Google AI Studio](https://aistudio.google.com/))
* A `.env` file to securely store your credentials.

---

### Installation & Setup

1. **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/corporate-jargon-translator.git](https://github.com/yourusername/corporate-jargon-translator.git)
    cd corporate-jargon-translator
    ```

2. **Install dependencies:**
    ```bash
    pip install python-dotenv requests google-genai
    ```

3. **Configure Environment Variables:**
    Create a file named `.env` in the root directory and add your API key:
    ```env
    GOOGLE_API_KEY=your_actual_api_key_here
    ```

---

### Usage

Run the script from your terminal:

```bash
python translator.py
```
---

### Example Interaction:

1. Select ```(1)``` to input your own jargon.
2. Input: "Let's socialize this deck to ensure cross-functional alignment."
3. Result: "Let's show these slides to the other teams to make sure they agree."

---

### Libraries Used

* ```google-genai```: For interacting with the Gemini 2.5 Flash model.
* ```requests```: To fetch random jargon from the Corporate BS Generator API.
* ```python-dotenv```: To manage API keys securely.
