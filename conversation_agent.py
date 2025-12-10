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
        
        cleaned_messages = history_object.get_cleaned_api_history(
            include_multimodal_content=False
        )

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