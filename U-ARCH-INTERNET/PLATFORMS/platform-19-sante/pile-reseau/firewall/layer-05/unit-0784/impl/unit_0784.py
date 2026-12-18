from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0784Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0784Result:
    if not key:
        raise ValueError("E_UNIT_0784_INVALID")
    if not value:
        raise ValueError("E_UNIT_0784_INVALID")
    return Unit0784Result(key=key, value=value)
