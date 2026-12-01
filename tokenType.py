from enum import Enum, auto
from dataclasses import dataclass

class TokenType(Enum):

    KW_INT=auto()
    KW_VOID=auto()
    KW_RETURN=auto()

    IDENTIFIER=auto()
    VAL_LITERAL=auto()

    OPEN_PARE=auto()
    CLOSE_PARE=auto()
    OPEN_BRACE=auto()
    CLOSE_BRACE=auto()
    SEMICOLON=auto()

@dataclass
class Token:
    type: TokenType
    value: str | int | None = None