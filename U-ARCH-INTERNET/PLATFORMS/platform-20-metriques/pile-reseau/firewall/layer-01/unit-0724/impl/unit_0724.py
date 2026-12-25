from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0724Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0724Result:
    if not key:
        raise ValueError("E_UNIT_0724_INVALID")
    if not value:
        raise ValueError("E_UNIT_0724_INVALID")
    return Unit0724Result(key=key, value=value)
