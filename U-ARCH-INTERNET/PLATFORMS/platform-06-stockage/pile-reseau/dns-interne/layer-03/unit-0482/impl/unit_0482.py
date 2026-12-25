from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0482Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0482Result:
    if not key:
        raise ValueError("E_UNIT_0482_INVALID")
    if not value:
        raise ValueError("E_UNIT_0482_INVALID")
    return Unit0482Result(key=key, value=value)
