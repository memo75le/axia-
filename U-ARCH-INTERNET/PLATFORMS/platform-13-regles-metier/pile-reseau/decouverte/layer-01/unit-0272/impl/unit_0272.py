from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0272Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0272Result:
    if not key:
        raise ValueError("E_UNIT_0272_INVALID")
    if not value:
        raise ValueError("E_UNIT_0272_INVALID")
    return Unit0272Result(key=key, value=value)
