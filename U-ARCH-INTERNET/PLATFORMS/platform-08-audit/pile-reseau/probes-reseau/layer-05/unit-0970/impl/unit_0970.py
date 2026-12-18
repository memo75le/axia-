from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0970Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0970Result:
    if not key:
        raise ValueError("E_UNIT_0970_INVALID")
    if not value:
        raise ValueError("E_UNIT_0970_INVALID")
    return Unit0970Result(key=key, value=value)
