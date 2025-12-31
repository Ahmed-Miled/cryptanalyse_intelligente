from crypto.caesar import decrypt_caesar
from crypto.scoring import linguistic_score

def break_caesar(ciphertext):
    results = []

    for key in range(26):
        plaintext = decrypt_caesar(ciphertext, key)
        score = linguistic_score(plaintext)
        results.append({
            "key": key,
            "text": plaintext,
            "score": score
        })

    # Classement automatique
    results.sort(key=lambda x: x["score"], reverse=True)
    return results
