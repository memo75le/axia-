from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0271Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0271Result:
    if not key:
        raise ValueError("E_UNIT_0271_INVALID")
    if not value:
        raise ValueError("E_UNIT_0271_INVALID")
    return Unit0271Result(key=key, value=value)
