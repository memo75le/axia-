from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0638Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0638Result:
    if not key:
        raise ValueError("E_UNIT_0638_INVALID")
    if not value:
        raise ValueError("E_UNIT_0638_INVALID")
    return Unit0638Result(key=key, value=value)
