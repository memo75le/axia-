from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0823Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0823Result:
    if not key:
        raise ValueError("E_UNIT_0823_INVALID")
    if not value:
        raise ValueError("E_UNIT_0823_INVALID")
    return Unit0823Result(key=key, value=value)
