from .azure_llm import AzureLLMClient
from .prompts import DEFAULT_PROMPT_TEMPLATE

class TestGenerator:
    def __init__(self, config):
        self.config = config
        azure_config = config.get('azure', {})
        self.llm_client = AzureLLMClient(
            deployment_name=azure_config.get('deployment_name'),
            api_version=azure_config.get('api_version'),
            temperature=azure_config.get('temperature', 0.7),
            max_tokens=azure_config.get('max_tokens', 2000)
        )
    
    def generate_test_code(self, source_code):
        prompt = DEFAULT_PROMPT_TEMPLATE.format(code=source_code)
        test_code = self.llm_client.generate_text(prompt)
        return test_code