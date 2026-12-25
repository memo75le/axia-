from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0818Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0818Result:
    if not key:
        raise ValueError("E_UNIT_0818_INVALID")
    if not value:
        raise ValueError("E_UNIT_0818_INVALID")
    return Unit0818Result(key=key, value=value)
