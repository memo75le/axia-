from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0619Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0619Result:
    if not key:
        raise ValueError("E_UNIT_0619_INVALID")
    if not value:
        raise ValueError("E_UNIT_0619_INVALID")
    return Unit0619Result(key=key, value=value)
