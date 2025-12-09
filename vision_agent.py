from groq import Groq
import base64
from dotenv import load_dotenv
import os
from history_agent import HistoryAgent

load_dotenv()


class VisionAgent:
    def __init__(self):
        load_dotenv()
        self.client = Groq(api_key=os.environ["GROQ_KEY"])


    @staticmethod
    def read_file(file_path):
        with open(file_path, "r") as file:
            return file.read()


    @staticmethod
    def read_image(image_path):
      with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')



    
def ask_vision_model(self, user_interaction, image_b64, history_object):
        
        multimodal_content = [
            {"type": "text", "text": user_interaction},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}},
        ]
        
        history_object.update_history(role="user", content=multimodal_content) 
        
        messages_to_send = history_object.get_history()
        
        response = self.client.chat.completions.create(
            messages=messages_to_send, 
            model="meta-llama/llama-4-scout-17b-16e-instruct",
        )
        
        assistant_content = response.choices[0].message.content
        history_object.update_history(role="assistant", content=assistant_content)

        return assistant_content


if __name__ == "__main__":
    vision_agent = VisionAgent()
    image_b64 = VisionAgent.read_image(image_path="./images/image_1.jpeg")
    response = vision_agent.ask_vision_model(
                                user_interaction="Ce monsieur t'as balancé aux flics, est ce que tu le reconnais ?",\
                                image_b64=image_b64,
                                history_object=HistoryAgent()
                                )

    print(response)