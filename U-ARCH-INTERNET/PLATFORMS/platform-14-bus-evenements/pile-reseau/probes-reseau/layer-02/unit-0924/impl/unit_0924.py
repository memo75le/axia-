from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0924Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0924Result:
    if not key:
        raise ValueError("E_UNIT_0924_INVALID")
    if not value:
        raise ValueError("E_UNIT_0924_INVALID")
    return Unit0924Result(key=key, value=value)
