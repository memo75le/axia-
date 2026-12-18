from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0971Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0971Result:
    if not key:
        raise ValueError("E_UNIT_0971_INVALID")
    if not value:
        raise ValueError("E_UNIT_0971_INVALID")
    return Unit0971Result(key=key, value=value)
