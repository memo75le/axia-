from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0030Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0030Result:
    if not key:
        raise ValueError("E_UNIT_0030_INVALID")
    if not value:
        raise ValueError("E_UNIT_0030_INVALID")
    return Unit0030Result(key=key, value=value)
