from openai import OpenAI



class DockerModel:
    '''
    The AI model will be pulled from Docker Models from the Docker Hub
    This class will set the model to be used for the tasks I will assign 
    it to perform
    '''
    def __init__(self, model_name: str):
        self.client = OpenAI(
            base_url='http://localhost:12434/engines/llama.cpp/v1',
            api_key='not-needed'
        )
        self.model_name = model_name

    def chat(self, messages: list[dict]) -> str:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=messages
            )
        
        return response.choices[0].message.content