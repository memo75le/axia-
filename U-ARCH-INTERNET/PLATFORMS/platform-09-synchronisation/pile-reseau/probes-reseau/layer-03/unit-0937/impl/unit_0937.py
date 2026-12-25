from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0937Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0937Result:
    if not key:
        raise ValueError("E_UNIT_0937_INVALID")
    if not value:
        raise ValueError("E_UNIT_0937_INVALID")
    return Unit0937Result(key=key, value=value)
