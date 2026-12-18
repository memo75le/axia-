from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0128Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0128Result:
    if not key:
        raise ValueError("E_UNIT_0128_INVALID")
    if not value:
        raise ValueError("E_UNIT_0128_INVALID")
    return Unit0128Result(key=key, value=value)
