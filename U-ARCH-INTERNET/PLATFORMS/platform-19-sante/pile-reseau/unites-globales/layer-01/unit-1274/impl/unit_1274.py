from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1274Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1274Result:
    if not key:
        raise ValueError("E_UNIT_1274_INVALID")
    if not value:
        raise ValueError("E_UNIT_1274_INVALID")
    return Unit1274Result(key=key, value=value)
