from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0710Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0710Result:
    if not key:
        raise ValueError("E_UNIT_0710_INVALID")
    if not value:
        raise ValueError("E_UNIT_0710_INVALID")
    return Unit0710Result(key=key, value=value)
