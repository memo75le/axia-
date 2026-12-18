from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0485Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0485Result:
    if not key:
        raise ValueError("E_UNIT_0485_INVALID")
    if not value:
        raise ValueError("E_UNIT_0485_INVALID")
    return Unit0485Result(key=key, value=value)
