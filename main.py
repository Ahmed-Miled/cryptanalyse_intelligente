from utils.file_reader import read_text_file
from crypto.analyzer import break_caesar

def main():
    # Lecture du message chiffré depuis un fichier
    message = read_text_file("data/message.txt")

    print("📄 Message chiffré lu depuis le fichier :")
    print(message)
    print("\n🔍 Lancement de la cryptanalyse...\n")

    results = break_caesar(message)

    for r in results[:5]:
        print(f"Clé {r['key']:2d} | Score {r['score']:.2f} | {r['text']}")

    print("\n✅ Texte clair le plus probable :")
    print("➡", results[0]["text"])

if __name__ == "__main__":
    main()
