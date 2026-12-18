from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0634Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0634Result:
    if not key:
        raise ValueError("E_UNIT_0634_INVALID")
    if not value:
        raise ValueError("E_UNIT_0634_INVALID")
    return Unit0634Result(key=key, value=value)
