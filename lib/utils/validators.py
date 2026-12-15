import re

KRA_PIN_PATTERN = re.compile(r"^[AP]\d{9}[A-Z]$")
PO_BOX_PATTERN = re.compile(r"^(?:P\.O\.\s*Box\s*)?\d{1,6}-\d{5}$", re.IGNORECASE)

def validate_kra_pin(pin):
    if not isinstance(pin, str) or not KRA_PIN_PATTERN.match(pin):
        raise ValueError("Invalid KRA PIN format. Expected format: P051234567X.")
    return pin

def validate_po_box(po_box):
    if not isinstance(po_box, str) or not PO_BOX_PATTERN.match(po_box):
        raise ValueError("Invalid P.O. Box format. Expected format: 12345-00100 or P.O. Box 12345-00100.")
    return po_box

def validate_greaterthan_zero(value, field_name="Value"):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        raise ValueError(f"{field_name} cannot be less than or equal to 0.")
    return value
