from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0973Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0973Result:
    if not key:
        raise ValueError("E_UNIT_0973_INVALID")
    if not value:
        raise ValueError("E_UNIT_0973_INVALID")
    return Unit0973Result(key=key, value=value)
