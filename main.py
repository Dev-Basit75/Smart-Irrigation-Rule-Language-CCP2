import sys
from pathlib import Path

from lexer import tokenize
from parser import Parser
from semantic_analyzer import SemanticAnalyzer
from errors import SIRLError


def compile_file(file_path):
    source = Path(file_path).read_text(encoding="utf-8-sig")

    print("\n========== SIRL COMPILER ==========")

    print("\n[1] Lexical Analysis")
    tokens = tokenize(source)
    print(f"Success: {len(tokens) - 1} tokens generated.")

    print("\n[2] Syntax Analysis")
    parser = Parser(tokens)
    parser.parse()
    print("Success: Syntax is valid.")

    print("\n[3] Semantic Analysis")
    analyzer = SemanticAnalyzer()
    analyzer.analyze(tokens)
    print("Success: Semantic checks passed.")

    print("\n===================================")
    print("COMPILATION SUCCESSFUL!")
    print("===================================")


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <filename.sirl>")
        return

    try:
        compile_file(sys.argv[1])
    except SIRLError as error:
        print(f"\nCOMPILATION ERROR: {error}")
        sys.exit(1)
    except FileNotFoundError:
        print("\nERROR: Source file not found.")
        sys.exit(1)


if __name__ == "__main__":
    main()

