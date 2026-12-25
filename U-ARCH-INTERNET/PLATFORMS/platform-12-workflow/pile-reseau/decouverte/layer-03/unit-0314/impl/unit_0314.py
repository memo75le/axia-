from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0314Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0314Result:
    if not key:
        raise ValueError("E_UNIT_0314_INVALID")
    if not value:
        raise ValueError("E_UNIT_0314_INVALID")
    return Unit0314Result(key=key, value=value)
