from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0717Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0717Result:
    if not key:
        raise ValueError("E_UNIT_0717_INVALID")
    if not value:
        raise ValueError("E_UNIT_0717_INVALID")
    return Unit0717Result(key=key, value=value)
