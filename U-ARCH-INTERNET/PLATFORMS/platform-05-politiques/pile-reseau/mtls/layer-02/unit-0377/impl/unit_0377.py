from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0377Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0377Result:
    if not key:
        raise ValueError("E_UNIT_0377_INVALID")
    if not value:
        raise ValueError("E_UNIT_0377_INVALID")
    return Unit0377Result(key=key, value=value)
