from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0208Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0208Result:
    if not key:
        raise ValueError("E_UNIT_0208_INVALID")
    if not value:
        raise ValueError("E_UNIT_0208_INVALID")
    return Unit0208Result(key=key, value=value)
