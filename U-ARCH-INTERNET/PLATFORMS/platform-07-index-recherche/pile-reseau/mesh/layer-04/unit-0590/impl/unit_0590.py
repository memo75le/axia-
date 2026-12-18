from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0590Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0590Result:
    if not key:
        raise ValueError("E_UNIT_0590_INVALID")
    if not value:
        raise ValueError("E_UNIT_0590_INVALID")
    return Unit0590Result(key=key, value=value)
