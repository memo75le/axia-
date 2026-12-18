from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0263Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0263Result:
    if not key:
        raise ValueError("E_UNIT_0263_INVALID")
    if not value:
        raise ValueError("E_UNIT_0263_INVALID")
    return Unit0263Result(key=key, value=value)
