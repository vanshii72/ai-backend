from sqlalchemy.orm import Session
from models import Memory

# TOOL 1 - Save Memory
def tool_save_memory(db: Session, key: str, value: str):
    existing = db.query(Memory).filter(Memory.key == key).first()

    if existing:
        existing.value = value
    else:
        new_memory = Memory(key=key, value=value)
        db.add(new_memory)

    db.commit()
    return {"key": key, "value": value, "status": "saved"}


# TOOL 2 - Get Memory
def tool_get_memory(db: Session, key: str):
    memory = db.query(Memory).filter(Memory.key == key).first()

    if memory:
        return {"key": key, "value": memory.value}
    return {"key": key, "value": None}


# TOOL 3 - Calculator
def tool_calculate(expression: str):
    try:
        result = eval(expression)  # ⚠️ Security Risk in production
        return {"result": result}
    except:
        return {"error": "Invalid expression"}
