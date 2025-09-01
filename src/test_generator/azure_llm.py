import os
from langchain.chat_models import AzureChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv

load_dotenv()

class AzureLLMClient:
    def __init__(self, deployment_name, api_version, temperature, max_tokens):
        self.llm = AzureChatOpenAI(
            deployment_name=deployment_name,
            openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            openai_api_base=os.getenv("AZURE_OPENAI_ENDPOINT"),
            openai_api_version=api_version,
            temperature=temperature,
            max_tokens=max_tokens,
        )
    
    def generate_text(self, prompt):
        message = HumanMessage(content=prompt)
        response = self.llm([message])
        return response.content