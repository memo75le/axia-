from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0864Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0864Result:
    if not key:
        raise ValueError("E_UNIT_0864_INVALID")
    if not value:
        raise ValueError("E_UNIT_0864_INVALID")
    return Unit0864Result(key=key, value=value)
