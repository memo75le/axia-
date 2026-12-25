from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0457Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0457Result:
    if not key:
        raise ValueError("E_UNIT_0457_INVALID")
    if not value:
        raise ValueError("E_UNIT_0457_INVALID")
    return Unit0457Result(key=key, value=value)
