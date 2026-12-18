from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0817Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0817Result:
    if not key:
        raise ValueError("E_UNIT_0817_INVALID")
    if not value:
        raise ValueError("E_UNIT_0817_INVALID")
    return Unit0817Result(key=key, value=value)
