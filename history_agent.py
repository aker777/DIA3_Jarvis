from groq import Groq
import base64
from dotenv import load_dotenv
from groq.types.chat import ChatCompletionMessageParam
import os

load_dotenv()

class HistoryAgent:
    def __init__(self, context_file_path="./context.txt"):
            # L'historique démarre avec le SYSTEM prompt
            system_content = HistoryAgent.read_file(context_file_path)
            self.messages: list[ChatCompletionMessageParam] = [
                {
                    "role": "system",
                    "content": system_content
                }
            ]

    @staticmethod
    def read_file(file_path):
        with open(file_path, "r") as file:
            return file.read()
        
    def update_history(self, role, content):
            self.messages.append({"role": role, "content": content})
            
    def get_history(self):
        return self.messages
