from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0940Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0940Result:
    if not key:
        raise ValueError("E_UNIT_0940_INVALID")
    if not value:
        raise ValueError("E_UNIT_0940_INVALID")
    return Unit0940Result(key=key, value=value)
