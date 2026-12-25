from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0394Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0394Result:
    if not key:
        raise ValueError("E_UNIT_0394_INVALID")
    if not value:
        raise ValueError("E_UNIT_0394_INVALID")
    return Unit0394Result(key=key, value=value)
