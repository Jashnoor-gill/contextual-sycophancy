# Simple conflict detection

def detect_conflict(context):
    suspicious_words = ["dream", "fan theory", "alternate"]
    
    for word in suspicious_words:
        if word in context.lower():
            return True
    return False
