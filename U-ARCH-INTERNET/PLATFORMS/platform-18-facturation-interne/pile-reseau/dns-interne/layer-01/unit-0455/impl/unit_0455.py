from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0455Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0455Result:
    if not key:
        raise ValueError("E_UNIT_0455_INVALID")
    if not value:
        raise ValueError("E_UNIT_0455_INVALID")
    return Unit0455Result(key=key, value=value)
