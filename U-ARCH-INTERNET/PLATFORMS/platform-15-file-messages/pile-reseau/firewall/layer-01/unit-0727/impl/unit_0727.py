from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0727Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0727Result:
    if not key:
        raise ValueError("E_UNIT_0727_INVALID")
    if not value:
        raise ValueError("E_UNIT_0727_INVALID")
    return Unit0727Result(key=key, value=value)
