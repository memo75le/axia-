from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0576Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0576Result:
    if not key:
        raise ValueError("E_UNIT_0576_INVALID")
    if not value:
        raise ValueError("E_UNIT_0576_INVALID")
    return Unit0576Result(key=key, value=value)
