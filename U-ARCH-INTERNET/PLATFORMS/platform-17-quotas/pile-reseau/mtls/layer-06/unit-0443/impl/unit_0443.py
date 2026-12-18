from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0443Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0443Result:
    if not key:
        raise ValueError("E_UNIT_0443_INVALID")
    if not value:
        raise ValueError("E_UNIT_0443_INVALID")
    return Unit0443Result(key=key, value=value)
