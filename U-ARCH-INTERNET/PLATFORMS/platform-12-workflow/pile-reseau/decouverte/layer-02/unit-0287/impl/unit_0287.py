from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0287Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0287Result:
    if not key:
        raise ValueError("E_UNIT_0287_INVALID")
    if not value:
        raise ValueError("E_UNIT_0287_INVALID")
    return Unit0287Result(key=key, value=value)
