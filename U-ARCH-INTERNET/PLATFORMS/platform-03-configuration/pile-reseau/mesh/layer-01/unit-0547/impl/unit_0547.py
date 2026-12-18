from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0547Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0547Result:
    if not key:
        raise ValueError("E_UNIT_0547_INVALID")
    if not value:
        raise ValueError("E_UNIT_0547_INVALID")
    return Unit0547Result(key=key, value=value)
