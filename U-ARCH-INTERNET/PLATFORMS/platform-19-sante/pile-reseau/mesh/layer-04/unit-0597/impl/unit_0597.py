from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0597Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0597Result:
    if not key:
        raise ValueError("E_UNIT_0597_INVALID")
    if not value:
        raise ValueError("E_UNIT_0597_INVALID")
    return Unit0597Result(key=key, value=value)
