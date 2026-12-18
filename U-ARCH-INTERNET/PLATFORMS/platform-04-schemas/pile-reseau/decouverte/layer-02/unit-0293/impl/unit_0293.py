from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0293Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0293Result:
    if not key:
        raise ValueError("E_UNIT_0293_INVALID")
    if not value:
        raise ValueError("E_UNIT_0293_INVALID")
    return Unit0293Result(key=key, value=value)
