"""
QuizApp - A Python-based quiz application
Author: Garv
"""

import requests
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

class QuizClient:
    def __init__(self):
      self.api_key = Config.API_KEY
      self.url = Config.URL
      self.params = {}

    def GetInput(self):
        limit = input("Number of questions (default 5):\n").strip() or "5"
        category = input("Category (e.g., Linux, DevOps):\n").strip()
        difficulty = input("Difficulty (Easy, Medium, Hard):\n").strip()

        self.params = {
            "apiKey": self.api_key,
            "limit": limit,
            "category": category,
            "difficulty": difficulty
        }

    def FetchQuiz(self):
        print("\nFetching quiz questions...\n")
        response = requests.get(self.url, params=self.params)
        if response.status_code == 200:
            questions = response.json()
            self.DisplayQuestions(questions)
        else:
            print(f"Failed to fetch quiz questions: {response.status_code} ({response.text})")

    def DisplayQuestions(self, questions):
        for i, q in enumerate(questions, start=1):
            print(f"Q{i}: {q['question']}\n")
            answers = [v for v in q['answers'].values() if v is not None]
            for answer in answers:
                print(f"- {answer}")
            print()

def main():
    client = QuizClient()
    client.GetInput()
    client.FetchQuiz()

if __name__ == '__main__':
    main()
