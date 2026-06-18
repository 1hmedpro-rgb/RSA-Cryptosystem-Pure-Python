from src.core import generate_keypair, encrypt, decrypt


def main():
    print("=== RSA en Python pur ===\n")

    # deux nombres premiers pas trop grands pour que ça reste lisible
    p = 61
    q = 53

    pub, priv = generate_keypair(p, q)
    print(f"Cle publique  (e, n) : {pub}")
    print(f"Cle privee    (d, n) : {priv}")

    message = "Bonjour !"
    print(f"\nMessage original : '{message}'")

    chiffre = encrypt(pub, message)
    print(f"Message chiffre  : {chiffre}")

    dechiffre = decrypt(priv, chiffre)
    print(f"Message déchiffré : '{dechiffre}'")

    if message == dechiffre:
        print("\nOK - déchiffrement réussi.")
    else:
        print("\nErreur - quelque chose s'est mal passé.")


if __name__ == "__main__":
    main()
