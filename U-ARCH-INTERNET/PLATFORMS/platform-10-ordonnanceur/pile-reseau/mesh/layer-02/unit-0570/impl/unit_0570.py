from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0570Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0570Result:
    if not key:
        raise ValueError("E_UNIT_0570_INVALID")
    if not value:
        raise ValueError("E_UNIT_0570_INVALID")
    return Unit0570Result(key=key, value=value)
