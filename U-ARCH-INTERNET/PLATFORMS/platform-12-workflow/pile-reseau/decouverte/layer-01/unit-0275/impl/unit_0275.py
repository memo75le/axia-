from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0275Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0275Result:
    if not key:
        raise ValueError("E_UNIT_0275_INVALID")
    if not value:
        raise ValueError("E_UNIT_0275_INVALID")
    return Unit0275Result(key=key, value=value)
