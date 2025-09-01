import argparse
import os
from utils.file_parser import parse_python_file, write_test_file
from utils.config_loader import load_config
from test_generator.core import TestGenerator

def main():
    parser = argparse.ArgumentParser(description='Generate unit tests for a Python file using Azure OpenAI and LangChain.')
    parser.add_argument('--input', required=True, help='Path to the Python file to analyze')
    parser.add_argument('--output', help='Directory to save the generated test file')
    parser.add_argument('--config', default='config/config.yaml', help='Path to the configuration file')
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Parse the input file
    source_code = parse_python_file(args.input)
    
    # Generate test code
    test_generator = TestGenerator(config)
    test_code = test_generator.generate_test_code(source_code)
    
    # Determine output path
    if args.output:
        output_dir = args.output
        base_name = os.path.basename(args.input)
        test_file_name = f"test_{base_name}"
        output_path = os.path.join(output_dir, test_file_name)
    else:
        # Save in the same directory as the input file
        dir_name = os.path.dirname(args.input)
        base_name = os.path.basename(args.input)
        test_file_name = f"test_{base_name}"
        output_path = os.path.join(dir_name, test_file_name)
    
    # Save the generated test code
    write_test_file(test_code, output_path)
    
    print(f"Test file generated at: {output_path}")

if __name__ == '__main__':
    main()