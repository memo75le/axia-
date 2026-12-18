from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0581Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0581Result:
    if not key:
        raise ValueError("E_UNIT_0581_INVALID")
    if not value:
        raise ValueError("E_UNIT_0581_INVALID")
    return Unit0581Result(key=key, value=value)
