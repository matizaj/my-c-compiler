from abc import ABC
from dataclasses import dataclass
from tokenType import Token, TokenType

class AST(ABC):
    pass

@dataclass
class Variable(AST):
    identifier: int

class Exp(AST):
    pass

class Statement(AST):
    pass

@dataclass
class Constant(Exp):
    value: int

@dataclass
class Return(Statement):
    exp: Exp

@dataclass
class Function(AST):
    name: str
    body: Statement 

@dataclass
class Program(AST):
    function_definition: Function

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0
    def peek(self)->Token | None:
        if self.pos<len(self.tokens):
            return self.tokens[self.pos]
        return None
    def take(self)->Token:
        token = self.peek()
        if token is None:
            raise SyntaxError("unexpected EOF")
        self.pos+=1
        return token
    
    def expect(self, expectedToken: TokenType)->Token:
        token = self.take()
        if token.type != expectedToken:
            raise SyntaxError(f"expected {expectedToken} instead of got {token.type}")
        return token
    
    def parse_exp(self)->Exp:
        token = self.expect(TokenType.VAL_LITERAL)
        return Constant(value=token.value)
    
    def parse_statement(self)->Statement:
        self.expect(TokenType.KW_RETURN)
        exp = self.parse_exp()
        self.expect(TokenType.SEMICOLON)
        return Return(exp=exp)

    def parse_function(self)->Function:
        self.expect(TokenType.KW_INT)
        id_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.OPEN_PARE)
        self.expect(TokenType.KW_VOID)
        self.expect(TokenType.CLOSE_PARE)
        self.expect(TokenType.OPEN_BRACE)

        body = self.parse_statement()

        self.expect(TokenType.CLOSE_BRACE)      
        return Function(name=id_token, body=body)  

    def parse_program(self) ->Program:
        func = self.parse_function()
        return Program(
            function_definition= func
        )


