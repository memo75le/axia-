from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0739Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0739Result:
    if not key:
        raise ValueError("E_UNIT_0739_INVALID")
    if not value:
        raise ValueError("E_UNIT_0739_INVALID")
    return Unit0739Result(key=key, value=value)
