#!/usr/bin/env python3
import argparse
import sys
from tokenType import Token, TokenType
from tokenRules import TOKEN_RULES, KEYWORDS


def lex(code: str) -> list[Token]:
    tokens=[]
    pos=0
    n=len(code)
    while pos<n:
        if code[pos].isspace():
            pos+=1
            continue
        matched=False
        for token_type, regex in TOKEN_RULES:
            match = regex.match(code, pos)
            if match:
                text = match.group(0)
                if token_type == TokenType.IDENTIFIER:
                    if text in KEYWORDS:
                        tokens.append(Token(type=KEYWORDS[text]))
                    else:
                        tokens.append(Token(TokenType.IDENTIFIER, text))
                elif token_type == TokenType.VAL_LITERAL:
                    tokens.append(Token(TokenType.VAL_LITERAL, int(text)))
                else:
                    tokens.append(Token(token_type))
                pos=match.end()
                matched=True
                break
        if not matched:
            print(f"Błąd leksykalny: Nieznany znak '{code[pos]}' na pozycji {pos}", file=sys.stderr) 
            sys.exit(1)
    return tokens



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", type=str, default="")
    parser.add_argument("--stage", choices=["lex", "parse", "codegen"])

    args =  parser.parse_args()

    print(f"{args.file}")

    try:
        with open("/Users/mateusz/dev/frontend_masters/learn_c/effective_c/return_2.c", 'r')as f:      
            content = f.read()  
            print(f"{content}")
        tokens=lex(content)
        print(f"tokens: {tokens}")
            
    except Exception as ex: 
        print(f"{ex}")



if __name__ == '__main__':
    main()

