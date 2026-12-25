from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0426Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0426Result:
    if not key:
        raise ValueError("E_UNIT_0426_INVALID")
    if not value:
        raise ValueError("E_UNIT_0426_INVALID")
    return Unit0426Result(key=key, value=value)
