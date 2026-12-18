from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1011Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1011Result:
    if not key:
        raise ValueError("E_UNIT_1011_INVALID")
    if not value:
        raise ValueError("E_UNIT_1011_INVALID")
    return Unit1011Result(key=key, value=value)
