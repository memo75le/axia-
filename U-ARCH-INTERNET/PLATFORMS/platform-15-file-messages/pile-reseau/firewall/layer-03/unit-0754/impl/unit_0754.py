from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0754Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0754Result:
    if not key:
        raise ValueError("E_UNIT_0754_INVALID")
    if not value:
        raise ValueError("E_UNIT_0754_INVALID")
    return Unit0754Result(key=key, value=value)
