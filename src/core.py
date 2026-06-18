from typing import Tuple, List


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """
    Euclide étendu : retourne (pgcd, u, v) avec a*u + b*v = pgcd.
    u et v sont les coefficients de Bézout.
    """
    if a == 0:
        return b, 0, 1

    gcd, u1, v1 = extended_gcd(b % a, a)

    # formules de remontée pour les coefficients
    u = v1 - (b // a) * u1
    v = u1

    return gcd, u, v


def mod_inverse(e: int, phi: int) -> int:
    # on utilise Euclide étendu pour trouver l'inverse de e mod phi
    # ça existe seulement si pgcd(e, phi) == 1
    gcd, u, _ = extended_gcd(e, phi)
    if gcd != 1:
        raise ValueError("Pas d'inverse modulaire : e et phi ne sont pas premiers entre eux.")

    # u peut sortir négatif selon les cas, on le remet dans [0, phi-1]
    return u % phi


def fast_mod_exp(base: int, exp: int, mod: int) -> int:
    # exponentiation rapide par carré successifs
    # sans ça, base**exp serait un nombre astronomique avant le modulo
    result = 1
    base = base % mod

    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod

    return result


def generate_keypair(p: int, q: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """
    Génère les clés RSA à partir de deux premiers p et q.
    Renvoie (clé_publique, clé_privée) sous la forme ((e, n), (d, n)).
    """
    n = p * q
    phi = (p - 1) * (q - 1)

    # e = 65537 est le choix standard (c'est un nombre de Fermat, premier avec beaucoup de phi)
    e = 65537
    if extended_gcd(e, phi)[0] != 1:
        # fallback si ça ne marche pas avec p et q choisis
        e = 3
        while extended_gcd(e, phi)[0] != 1:
            e += 2

    d = mod_inverse(e, phi)

    return ((e, n), (d, n))


def encrypt(public_key: Tuple[int, int], plaintext: str) -> List[int]:
    # chaque caractère -> valeur ASCII -> on applique RSA
    e, n = public_key
    return [fast_mod_exp(ord(c), e, n) for c in plaintext]


def decrypt(private_key: Tuple[int, int], ciphertext: List[int]) -> str:
    # inverse du chiffrement : on retrouve chaque valeur ASCII puis le char
    d, n = private_key
    return "".join(chr(fast_mod_exp(c, d, n)) for c in ciphertext)
