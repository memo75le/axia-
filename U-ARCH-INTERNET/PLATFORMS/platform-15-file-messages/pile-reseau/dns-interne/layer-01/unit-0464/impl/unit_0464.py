from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0464Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0464Result:
    if not key:
        raise ValueError("E_UNIT_0464_INVALID")
    if not value:
        raise ValueError("E_UNIT_0464_INVALID")
    return Unit0464Result(key=key, value=value)
