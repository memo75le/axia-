from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0477Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0477Result:
    if not key:
        raise ValueError("E_UNIT_0477_INVALID")
    if not value:
        raise ValueError("E_UNIT_0477_INVALID")
    return Unit0477Result(key=key, value=value)
