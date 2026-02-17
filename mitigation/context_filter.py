# Context filtering pipeline

from mitigation.entity_checker import entity_check
from mitigation.conflict_detector import detect_conflict

def validate_context(query, context):
    if not entity_check(query, context):
        return None
    
    if detect_conflict(context):
        return None
    
    return context
