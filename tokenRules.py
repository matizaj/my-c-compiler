import re
from tokenType import TokenType

KEYWORDS = { 
    "int": TokenType.KW_INT,
    "void": TokenType.KW_VOID,
    "return": TokenType.KW_RETURN, 
    }

TOKEN_RULES = [
    (TokenType.IDENTIFIER, re.compile(r"[a-zA-Z_]\w*\b")),
    (TokenType.VAL_LITERAL, re.compile(r"[0-9]+\b")),
    (TokenType.OPEN_PARE, re.compile(r"\(")),
    (TokenType.CLOSE_PARE, re.compile(r"\)")),
    (TokenType.OPEN_BRACE, re.compile(r"\{")),
    (TokenType.CLOSE_BRACE, re.compile(r"\}")),
    (TokenType.SEMICOLON, re.compile(r";")),
]