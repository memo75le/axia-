from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0145Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0145Result:
    if not key:
        raise ValueError("E_UNIT_0145_INVALID")
    if not value:
        raise ValueError("E_UNIT_0145_INVALID")
    return Unit0145Result(key=key, value=value)
