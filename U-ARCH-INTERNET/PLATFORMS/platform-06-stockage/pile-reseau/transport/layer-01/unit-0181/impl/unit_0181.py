from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0181Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0181Result:
    if not key:
        raise ValueError("E_UNIT_0181_INVALID")
    if not value:
        raise ValueError("E_UNIT_0181_INVALID")
    return Unit0181Result(key=key, value=value)
