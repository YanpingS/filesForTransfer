#!/usr/bin/env python3

import os
import argparse
import google.generativeai as genai

def main():
    """
    The main function to run the Gemini AI search.
    """
    parser = argparse.ArgumentParser(description="Search with Gemini AI.")
    parser.add_argument("query", help="The search query.")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: The GEMINI_API_KEY environment variable is not set.")
        return

    genai.configure(api_key=api_key)

    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(args.query)
        print(response.text)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
