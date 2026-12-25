from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0682Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0682Result:
    if not key:
        raise ValueError("E_UNIT_0682_INVALID")
    if not value:
        raise ValueError("E_UNIT_0682_INVALID")
    return Unit0682Result(key=key, value=value)
