from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0613Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0613Result:
    if not key:
        raise ValueError("E_UNIT_0613_INVALID")
    if not value:
        raise ValueError("E_UNIT_0613_INVALID")
    return Unit0613Result(key=key, value=value)
