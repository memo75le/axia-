from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0625Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0625Result:
    if not key:
        raise ValueError("E_UNIT_0625_INVALID")
    if not value:
        raise ValueError("E_UNIT_0625_INVALID")
    return Unit0625Result(key=key, value=value)
