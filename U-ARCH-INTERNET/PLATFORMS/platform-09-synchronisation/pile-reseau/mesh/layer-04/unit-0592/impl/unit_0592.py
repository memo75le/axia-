from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0592Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0592Result:
    if not key:
        raise ValueError("E_UNIT_0592_INVALID")
    if not value:
        raise ValueError("E_UNIT_0592_INVALID")
    return Unit0592Result(key=key, value=value)
