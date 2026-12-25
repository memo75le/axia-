from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0897Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0897Result:
    if not key:
        raise ValueError("E_UNIT_0897_INVALID")
    if not value:
        raise ValueError("E_UNIT_0897_INVALID")
    return Unit0897Result(key=key, value=value)
