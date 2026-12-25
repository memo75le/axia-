from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1031Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1031Result:
    if not key:
        raise ValueError("E_UNIT_1031_INVALID")
    if not value:
        raise ValueError("E_UNIT_1031_INVALID")
    return Unit1031Result(key=key, value=value)
