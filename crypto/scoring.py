FREQ_FR = {
    'A': 8.13, 'B': 0.93, 'C': 3.15, 'D': 3.55, 'E': 17.26,
    'F': 1.12, 'G': 0.97, 'H': 0.85, 'I': 7.34, 'J': 0.45,
    'K': 0.02, 'L': 5.69, 'M': 2.87, 'N': 7.10, 'O': 5.28,
    'P': 2.80, 'Q': 1.21, 'R': 6.64, 'S': 8.14, 'T': 7.22,
    'U': 6.38, 'V': 1.64, 'W': 0.03, 'X': 0.41, 'Y': 0.28,
    'Z': 0.15
}

def linguistic_score(text):
    score = 0
    count = 0
    for c in text:
        if c in FREQ_FR:
            score += FREQ_FR[c]
            count += 1
    return score / count if count > 0 else 0
