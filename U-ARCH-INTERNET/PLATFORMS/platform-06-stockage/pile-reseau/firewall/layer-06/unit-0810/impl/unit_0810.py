from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0810Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0810Result:
    if not key:
        raise ValueError("E_UNIT_0810_INVALID")
    if not value:
        raise ValueError("E_UNIT_0810_INVALID")
    return Unit0810Result(key=key, value=value)
