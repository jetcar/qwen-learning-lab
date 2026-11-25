"""Synthetic, versioned fixtures. Held-out tasks must not be used for repair."""
TASKS = [
    {"id": "d1", "split": "dev", "text": "Calculate 19.99 * 7.", "expected": "139.93", "tags": ["decimal"]},
    {"id": "d2", "split": "dev", "text": "Calculate 0.1 + 0.2.", "expected": "0.30", "tags": ["decimal"]},
    {"id": "d3", "split": "dev", "text": "What is 17% of 238.40?", "expected": "40.53", "tags": ["percent"]},
    {"id": "d4", "split": "dev", "text": "Calculate 98765.43 * 123.45.", "expected": "12192592.33", "tags": ["decimal"]},
    {"id": "d5", "split": "dev", "text": "Split 100 equally among 3 people. Give one share, round only the final result.", "expected": "33.33", "tags": ["division"]},
    {"id": "d6", "split": "dev", "text": "Price is 149.90. Apply a 12% discount, then 24% tax to the discounted price. Round only the final result.", "expected": "163.57", "tags": ["percent"]},
    {"id": "h1", "split": "heldout", "text": "Calculate 83647.29 * 47.63.", "expected": "3984120.42", "tags": ["decimal"]},
    {"id": "h2", "split": "heldout", "text": "Price is 237.85. Apply an 18% discount, then 22% tax to the discounted price. Round only the final result.", "expected": "237.95", "tags": ["percent"]},
    {"id": "h3", "split": "heldout", "text": "Calculate (84.17 + 29.38) / 7. Round only the final result.", "expected": "16.22", "tags": ["division"]},
    {"id": "h4", "split": "heldout", "text": "Calculate -1.005. Use ROUND_HALF_UP to two decimal places.", "expected": "-1.01", "tags": ["rounding"]},
]
