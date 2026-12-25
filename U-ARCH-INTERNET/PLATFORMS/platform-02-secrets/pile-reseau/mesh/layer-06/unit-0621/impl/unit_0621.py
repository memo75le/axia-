from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0621Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0621Result:
    if not key:
        raise ValueError("E_UNIT_0621_INVALID")
    if not value:
        raise ValueError("E_UNIT_0621_INVALID")
    return Unit0621Result(key=key, value=value)
