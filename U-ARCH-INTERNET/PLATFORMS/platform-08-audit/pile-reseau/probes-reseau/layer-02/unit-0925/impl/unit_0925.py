from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0925Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0925Result:
    if not key:
        raise ValueError("E_UNIT_0925_INVALID")
    if not value:
        raise ValueError("E_UNIT_0925_INVALID")
    return Unit0925Result(key=key, value=value)
