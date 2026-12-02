#!/usr/bin/env python3
import argparse
from ast import Parser
from lexer import Lexer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", type=str, default="")
    parser.add_argument("--stage", choices=["lex", "parse", "codegen"])

    args =  parser.parse_args()

    print(f"{args.file}")

    try:
        with open(args.file, 'r')as f:      
            content = f.read()  
            print(f"{content}")
        lexer = Lexer(content)
        tokens=lexer.lex()
        parser = Parser(tokens)
        ast = parser.parse_program()
        print(f"tokens: {tokens}")
        print(f"ast: {ast}")
            
    except Exception as ex: 
        print(f"{ex}")



if __name__ == '__main__':
    main()

