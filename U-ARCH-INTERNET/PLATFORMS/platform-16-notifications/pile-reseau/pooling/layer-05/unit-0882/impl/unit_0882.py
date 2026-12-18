from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0882Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0882Result:
    if not key:
        raise ValueError("E_UNIT_0882_INVALID")
    if not value:
        raise ValueError("E_UNIT_0882_INVALID")
    return Unit0882Result(key=key, value=value)
