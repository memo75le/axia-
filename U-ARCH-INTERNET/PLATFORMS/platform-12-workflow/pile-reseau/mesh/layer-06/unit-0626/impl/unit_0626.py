from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0626Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0626Result:
    if not key:
        raise ValueError("E_UNIT_0626_INVALID")
    if not value:
        raise ValueError("E_UNIT_0626_INVALID")
    return Unit0626Result(key=key, value=value)
