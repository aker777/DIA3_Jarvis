from groq import Groq
from dotenv import load_dotenv
import os
from history_agent import HistoryAgent

class ConversationAgent:
    def __init__(self):
        load_dotenv()
        self.client = Groq(api_key=os.environ["GROQ_KEY"])


    @staticmethod
    def read_file(file_path):
        with open(file_path , "r") as file:
            return file.read()



    def ask_llm(self, user_interaction, model, history_object):

        history_object.update_history(role="user", content=user_interaction)
        
        messages_to_send = history_object.get_history().copy()

        cleaned_messages = []
        for message in messages_to_send:
            cleaned_message = message.copy() 
            
            if "image_url" in cleaned_message:
                del cleaned_message["image_url"]
            
            if isinstance(cleaned_message.get("content"), list):
                try:
                    text_content = next(item['text'] for item in cleaned_message['content'] if item['type'] == 'text')
                    cleaned_message['content'] = text_content
                except (StopIteration, KeyError):
                    cleaned_message['content'] = ""
            
            cleaned_messages.append(cleaned_message)

        response = self.client.chat.completions.create(
            messages=cleaned_messages,
            model=model
        )
        
        assistant_content = response.choices[0].message.content
        history_object.update_history(role="assistant", content=assistant_content)

        return response



    def terminal_user_interface(self, model):
        while True:
            user_interaction = input("Vous : ")
            if user_interaction.lower() == "exit":
                break
            elif user_interaction == "":
                print("Jarvis : Vous n'avez rien à dire ?")
            else:
                response = self.ask_llm(user_interaction=user_interaction, model=model, history_object=HistoryAgent()) 
                print(f"Jarvis : {response}")





if __name__ == "__main__":
    conversation_agent = ConversationAgent()
    conversation_agent.terminal_user_interface(model="openai/gpt-oss-120b")