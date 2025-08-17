# Gemini AI Search

This script uses the Gemini API to perform AI searches from the command line.

## Setup

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Get a Gemini API Key:**

    You can get a free API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

3.  **Set the API Key Environment Variable:**

    Set the `GEMINI_API_KEY` environment variable to your API key.

    On Linux or macOS:
    ```bash
    export GEMINI_API_KEY="YOUR_API_KEY"
    ```

    On Windows:
    ```powershell
    $env:GEMINI_API_KEY="YOUR_API_KEY"
    ```

    Replace `"YOUR_API_KEY"` with the API key you obtained.

## Usage

Run the script from your terminal with a query:

```bash
python gemini_search.py "What is the capital of France?"
```

The script will print the response from the Gemini API.
