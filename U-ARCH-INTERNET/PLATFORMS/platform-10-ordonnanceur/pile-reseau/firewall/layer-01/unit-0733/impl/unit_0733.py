from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0733Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0733Result:
    if not key:
        raise ValueError("E_UNIT_0733_INVALID")
    if not value:
        raise ValueError("E_UNIT_0733_INVALID")
    return Unit0733Result(key=key, value=value)
