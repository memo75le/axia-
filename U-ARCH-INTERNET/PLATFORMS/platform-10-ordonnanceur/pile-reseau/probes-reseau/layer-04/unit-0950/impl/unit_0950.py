from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0950Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0950Result:
    if not key:
        raise ValueError("E_UNIT_0950_INVALID")
    if not value:
        raise ValueError("E_UNIT_0950_INVALID")
    return Unit0950Result(key=key, value=value)
