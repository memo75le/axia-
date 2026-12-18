from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0860Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0860Result:
    if not key:
        raise ValueError("E_UNIT_0860_INVALID")
    if not value:
        raise ValueError("E_UNIT_0860_INVALID")
    return Unit0860Result(key=key, value=value)
