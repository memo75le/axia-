from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0889Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0889Result:
    if not key:
        raise ValueError("E_UNIT_0889_INVALID")
    if not value:
        raise ValueError("E_UNIT_0889_INVALID")
    return Unit0889Result(key=key, value=value)
