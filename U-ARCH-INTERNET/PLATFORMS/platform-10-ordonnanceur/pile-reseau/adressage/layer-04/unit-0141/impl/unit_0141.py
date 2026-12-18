from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0141Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0141Result:
    if not key:
        raise ValueError("E_UNIT_0141_INVALID")
    if not value:
        raise ValueError("E_UNIT_0141_INVALID")
    return Unit0141Result(key=key, value=value)
