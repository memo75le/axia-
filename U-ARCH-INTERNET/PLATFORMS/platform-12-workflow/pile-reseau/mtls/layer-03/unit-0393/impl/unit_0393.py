from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0393Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0393Result:
    if not key:
        raise ValueError("E_UNIT_0393_INVALID")
    if not value:
        raise ValueError("E_UNIT_0393_INVALID")
    return Unit0393Result(key=key, value=value)
