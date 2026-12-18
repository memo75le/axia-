from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0481Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0481Result:
    if not key:
        raise ValueError("E_UNIT_0481_INVALID")
    if not value:
        raise ValueError("E_UNIT_0481_INVALID")
    return Unit0481Result(key=key, value=value)
