from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0308Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0308Result:
    if not key:
        raise ValueError("E_UNIT_0308_INVALID")
    if not value:
        raise ValueError("E_UNIT_0308_INVALID")
    return Unit0308Result(key=key, value=value)
