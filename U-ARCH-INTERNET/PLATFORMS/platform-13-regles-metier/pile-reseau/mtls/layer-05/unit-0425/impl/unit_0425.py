from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0425Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0425Result:
    if not key:
        raise ValueError("E_UNIT_0425_INVALID")
    if not value:
        raise ValueError("E_UNIT_0425_INVALID")
    return Unit0425Result(key=key, value=value)
