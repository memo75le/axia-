from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0454Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0454Result:
    if not key:
        raise ValueError("E_UNIT_0454_INVALID")
    if not value:
        raise ValueError("E_UNIT_0454_INVALID")
    return Unit0454Result(key=key, value=value)
