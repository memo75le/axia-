from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0274Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0274Result:
    if not key:
        raise ValueError("E_UNIT_0274_INVALID")
    if not value:
        raise ValueError("E_UNIT_0274_INVALID")
    return Unit0274Result(key=key, value=value)
