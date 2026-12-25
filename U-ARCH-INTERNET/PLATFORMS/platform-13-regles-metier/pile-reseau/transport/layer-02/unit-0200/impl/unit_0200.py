from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0200Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0200Result:
    if not key:
        raise ValueError("E_UNIT_0200_INVALID")
    if not value:
        raise ValueError("E_UNIT_0200_INVALID")
    return Unit0200Result(key=key, value=value)
