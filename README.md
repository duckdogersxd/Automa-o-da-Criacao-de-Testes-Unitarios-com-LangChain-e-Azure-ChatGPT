# Automação da Criação de Testes Unitários com LangChain e Azure ChatGPT

Este projeto demonstra como utilizar modelos de linguagem (LLMs) através do LangChain em conjunto com o Azure ChatGPT para automatizar a criação de testes unitários.

---

## 📋 Descrição

Automatize a geração de testes unitários para código Python utilizando:
- **LangChain**: Orquestração de prompts e gestão do fluxo de trabalho com LLMs
- **Azure OpenAI Service**: Provedor do modelo de linguagem (ChatGPT)
- **unittest**: Framework para estrutura de testes unitários

---

## 🚀 Funcionalidades

- Análise automática de código fonte Python
- Geração contextual de testes unitários
- Suporte a múltiplos níveis de cobertura de testes
- Configuração personalizável via arquivo YAML
- Saída formatada em arquivos Python prontos para execução

---

## 🛠️ Tecnologias Utilizadas

- Python 3.8+
- LangChain
- Azure OpenAI API
- PyYAML
- python-dotenv

---

## ⚙️ Configuração

1. **Clone o repositório:**
    ```bash
    git clone <url-do-repositorio>
    cd unit-test-automation
    ```

2. **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3. **Configure as variáveis de ambiente:**
    ```bash
    cp .env.example .env
    ```
    Edite o arquivo `.env` com suas credenciais do Azure:
    ```
    AZURE_OPENAI_API_KEY=sua_chave_aqui
    AZURE_OPENAI_ENDPOINT=https://seu_endpoint.openai.azure.com/
    AZURE_OPENAI_DEPLOYMENT_NAME=nome_da_sua_implantação
    AZURE_OPENAI_API_VERSION=2023-05-15
    ```

4. **Configure o arquivo YAML** em `config/config.yaml` conforme suas necessidades.

---

## 🎯 Utilização

Execute o script principal passando o arquivo a ser analisado:

```bash
python src/main.py --input examples/sample_code.py --output examples/generated_tests/
```

**Parâmetros disponíveis:**
- `--input`: Caminho para o arquivo Python a ser analisado (**obrigatório**)
- `--output`: Diretório onde os testes serão salvos (opcional)
- `--config`: Caminho para arquivo de configuração personalizado (opcional)

---

## 📝 Exemplo de Entrada e Saída

**Código fonte** (`examples/sample_code.py`):

```python
def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def is_even(number):
    return number % 2 == 0
```

**Testes gerados** (`examples/generated_tests/test_sample_code.py`):

```python
import unittest
from sample_code import calculate_average, is_even

class TestSampleCode(unittest.TestCase):
    def test_calculate_average_empty_list(self):
        self.assertEqual(calculate_average([]), 0)
    
    def test_calculate_average_positive_numbers(self):
        self.assertEqual(calculate_average([1, 2, 3, 4, 5]), 3.0)
    
    def test_is_even_with_even_number(self):
        self.assertTrue(is_even(4))
    
    def test_is_even_with_odd_number(self):
        self.assertFalse(is_even(7))

if __name__ == '__main__':
    unittest.main()
```

---

## 🔧 Configuração Avançada

O arquivo `config/config.yaml` permite personalizar:
- Modelo de LLM a ser utilizado
- Prompt templates para geração de testes
- Parâmetros de geração (temperature, max_tokens, etc.)
- Padrões de nomenclatura de testes
- Configurações de cobertura desejada

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
1. Fazer um fork do projeto
2. Criar uma branch para sua feature:
    ```bash
    git checkout -b feature/AmazingFeature
    ```
3. Commitar suas mudanças:
    ```bash
    git commit -m 'Add some AmazingFeature'
    ```
4. Fazer push para a branch:
    ```bash
    git push origin feature/AmazingFeature
    ```
5. Abrir um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.

---

## 📞 Suporte

Para dúvidas ou problemas:
- Consulte a documentação no código
- Abra uma issue no repositório
- Entre em contato através do email disponibilizado no perfil

---

## 🔮 Próximos Passos

Possíveis melhorias futuras:
- Suporte a outras linguagens de programação
- Integração com frameworks de teste adicionais (pytest, jest, etc.)
- Plugin para IDEs populares (VSCode, PyCharm)
- Análise de cobertura de código automatizada
- Modo interativo para refinamento de testes

