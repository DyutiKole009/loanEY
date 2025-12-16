def compute_credit_score(income, loan):
    score = 650
    if income > 60000: score += 50
    if loan > income * 18: score -= 80
    return max(300, min(score, 900))

def calculate_emi(principal, rate, months):
    r = (rate / 12) / 100
    return round((principal * r * (1 + r) ** months) / ((1 + r) ** months - 1), 2)
