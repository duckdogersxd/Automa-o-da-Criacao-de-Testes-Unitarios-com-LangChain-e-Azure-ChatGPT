import os

def parse_python_file(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
    return content

def write_test_file(content, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as file:
        file.write(content)
    return output_path