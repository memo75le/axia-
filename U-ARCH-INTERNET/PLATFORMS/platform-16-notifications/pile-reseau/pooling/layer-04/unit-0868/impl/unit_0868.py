from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0868Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0868Result:
    if not key:
        raise ValueError("E_UNIT_0868_INVALID")
    if not value:
        raise ValueError("E_UNIT_0868_INVALID")
    return Unit0868Result(key=key, value=value)
