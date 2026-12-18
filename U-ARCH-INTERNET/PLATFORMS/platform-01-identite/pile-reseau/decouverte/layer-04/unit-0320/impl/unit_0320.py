from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0320Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0320Result:
    if not key:
        raise ValueError("E_UNIT_0320_INVALID")
    if not value:
        raise ValueError("E_UNIT_0320_INVALID")
    return Unit0320Result(key=key, value=value)
