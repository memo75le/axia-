from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0646Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0646Result:
    if not key:
        raise ValueError("E_UNIT_0646_INVALID")
    if not value:
        raise ValueError("E_UNIT_0646_INVALID")
    return Unit0646Result(key=key, value=value)
