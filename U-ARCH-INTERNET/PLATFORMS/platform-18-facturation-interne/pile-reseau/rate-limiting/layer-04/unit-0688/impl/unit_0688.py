from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0688Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0688Result:
    if not key:
        raise ValueError("E_UNIT_0688_INVALID")
    if not value:
        raise ValueError("E_UNIT_0688_INVALID")
    return Unit0688Result(key=key, value=value)
