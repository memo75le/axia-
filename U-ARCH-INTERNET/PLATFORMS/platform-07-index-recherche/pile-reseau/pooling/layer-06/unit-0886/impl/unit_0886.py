from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0886Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0886Result:
    if not key:
        raise ValueError("E_UNIT_0886_INVALID")
    if not value:
        raise ValueError("E_UNIT_0886_INVALID")
    return Unit0886Result(key=key, value=value)
