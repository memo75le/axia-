from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0186Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0186Result:
    if not key:
        raise ValueError("E_UNIT_0186_INVALID")
    if not value:
        raise ValueError("E_UNIT_0186_INVALID")
    return Unit0186Result(key=key, value=value)
