from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0648Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0648Result:
    if not key:
        raise ValueError("E_UNIT_0648_INVALID")
    if not value:
        raise ValueError("E_UNIT_0648_INVALID")
    return Unit0648Result(key=key, value=value)
