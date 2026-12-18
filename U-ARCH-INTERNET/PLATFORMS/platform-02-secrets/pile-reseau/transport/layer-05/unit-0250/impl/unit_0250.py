from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0250Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0250Result:
    if not key:
        raise ValueError("E_UNIT_0250_INVALID")
    if not value:
        raise ValueError("E_UNIT_0250_INVALID")
    return Unit0250Result(key=key, value=value)
