from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0363Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0363Result:
    if not key:
        raise ValueError("E_UNIT_0363_INVALID")
    if not value:
        raise ValueError("E_UNIT_0363_INVALID")
    return Unit0363Result(key=key, value=value)
