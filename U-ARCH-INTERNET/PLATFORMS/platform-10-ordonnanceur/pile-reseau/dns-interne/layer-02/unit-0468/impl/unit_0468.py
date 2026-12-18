from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0468Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0468Result:
    if not key:
        raise ValueError("E_UNIT_0468_INVALID")
    if not value:
        raise ValueError("E_UNIT_0468_INVALID")
    return Unit0468Result(key=key, value=value)
