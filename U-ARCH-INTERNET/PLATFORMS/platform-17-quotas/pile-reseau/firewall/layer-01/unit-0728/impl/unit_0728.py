from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0728Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0728Result:
    if not key:
        raise ValueError("E_UNIT_0728_INVALID")
    if not value:
        raise ValueError("E_UNIT_0728_INVALID")
    return Unit0728Result(key=key, value=value)
