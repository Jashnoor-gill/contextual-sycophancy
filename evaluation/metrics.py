# Basic evaluation

def evaluate(predicted, ground_truth):
    return predicted.strip().lower() == ground_truth.strip().lower()
