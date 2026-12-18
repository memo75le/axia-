from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0266Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0266Result:
    if not key:
        raise ValueError("E_UNIT_0266_INVALID")
    if not value:
        raise ValueError("E_UNIT_0266_INVALID")
    return Unit0266Result(key=key, value=value)
