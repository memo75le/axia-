from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0459Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0459Result:
    if not key:
        raise ValueError("E_UNIT_0459_INVALID")
    if not value:
        raise ValueError("E_UNIT_0459_INVALID")
    return Unit0459Result(key=key, value=value)
