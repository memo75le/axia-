from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0245Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0245Result:
    if not key:
        raise ValueError("E_UNIT_0245_INVALID")
    if not value:
        raise ValueError("E_UNIT_0245_INVALID")
    return Unit0245Result(key=key, value=value)
