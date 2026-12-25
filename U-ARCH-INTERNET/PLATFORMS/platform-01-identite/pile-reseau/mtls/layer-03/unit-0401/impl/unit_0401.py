from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0401Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0401Result:
    if not key:
        raise ValueError("E_UNIT_0401_INVALID")
    if not value:
        raise ValueError("E_UNIT_0401_INVALID")
    return Unit0401Result(key=key, value=value)
