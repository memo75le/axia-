from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0979Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0979Result:
    if not key:
        raise ValueError("E_UNIT_0979_INVALID")
    if not value:
        raise ValueError("E_UNIT_0979_INVALID")
    return Unit0979Result(key=key, value=value)
