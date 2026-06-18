import pytest
from src.core import extended_gcd, mod_inverse, fast_mod_exp, generate_keypair, encrypt, decrypt


def test_extended_gcd():
    # pgcd(30, 20) = 10, et on vérifie l'identité de Bézout
    gcd, u, v = extended_gcd(30, 20)
    assert gcd == 10
    assert 30 * u + 20 * v == 10


def test_mod_inverse():
    # 3 * 4 = 12 = 1 mod 11
    assert mod_inverse(3, 11) == 4

    # pgcd(2, 4) != 1 donc pas d'inverse
    with pytest.raises(ValueError):
        mod_inverse(2, 4)


def test_fast_mod_exp():
    assert fast_mod_exp(2, 10, 1000) == 24   # 2^10 = 1024, 1024 % 1000 = 24
    assert fast_mod_exp(5, 3, 13) == 8        # 5^3 = 125, 125 % 13 = 8


def test_chiffrement_dechiffrement():
    p, q = 61, 53
    pub, priv = generate_keypair(p, q)

    msg = "Test"
    code = encrypt(pub, msg)
    assert code != list(msg)  # le message doit avoir changé

    assert decrypt(priv, code) == msg  # et on doit retrouver l'original
