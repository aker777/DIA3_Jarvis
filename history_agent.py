from groq import Groq
from dotenv import load_dotenv
from groq.types.chat import ChatCompletionMessageParam
import copy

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
        
    def update_history(self, role, content, image_url=None):
        message_data = {"role": role, "content": content}
        
        if image_url:
            message_data["image_url"] = image_url 
            
        self.messages.append(message_data)
        
    def get_history(self):
        return self.messages

    def get_cleaned_api_history(self, include_multimodal_content=False, current_multimodal_content=None):
        messages_to_send = copy.deepcopy(self.messages)
        
        for i, message in enumerate(messages_to_send):
            
            if "image_url" in message:
                del message["image_url"]

            if isinstance(message.get("content"), list):
                try:
                    text_content = next(item['text'] for item in message['content'] if item['type'] == 'text')
                    message['content'] = text_content
                except (StopIteration, KeyError):
                    message['content'] = ""

        if include_multimodal_content and current_multimodal_content is not None:
            
            if messages_to_send[-1]["role"] == "user":
                messages_to_send[-1]["content"] = current_multimodal_content
            else:
                pass

        return messages_to_send
