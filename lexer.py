
import sys
from tokenType import Token, TokenType
from tokenRules import TOKEN_RULES, KEYWORDS

class Lexer:
    def __init__(self, code: str):
        self.code = code
    def lex(self) -> list[Token]:
        tokens=[]
        pos=0
        n=len(self.code)
        while pos<n:
            if self.code[pos].isspace():
                pos+=1
                continue
            matched=False
            for token_type, regex in TOKEN_RULES:
                match = regex.match(self.code, pos)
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
                print(f"Błąd leksykalny: Nieznany znak '{self.code[pos]}' na pozycji {pos}", file=sys.stderr) 
                sys.exit(1)
        return tokens