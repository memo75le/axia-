from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0439Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0439Result:
    if not key:
        raise ValueError("E_UNIT_0439_INVALID")
    if not value:
        raise ValueError("E_UNIT_0439_INVALID")
    return Unit0439Result(key=key, value=value)
