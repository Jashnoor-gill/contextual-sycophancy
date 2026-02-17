# Detect entity mismatch

def entity_check(query, context):
    if "dream sequence" in context.lower():
        return False
    return True
