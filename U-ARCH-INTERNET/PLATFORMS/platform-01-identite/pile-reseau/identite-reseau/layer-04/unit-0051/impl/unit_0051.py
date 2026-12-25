from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0051Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0051Result:
    if not key:
        raise ValueError("E_UNIT_0051_INVALID")
    if not value:
        raise ValueError("E_UNIT_0051_INVALID")
    return Unit0051Result(key=key, value=value)
