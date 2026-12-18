from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0270Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0270Result:
    if not key:
        raise ValueError("E_UNIT_0270_INVALID")
    if not value:
        raise ValueError("E_UNIT_0270_INVALID")
    return Unit0270Result(key=key, value=value)
