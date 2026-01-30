from math import gcd

def is_prime(n: int ) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def egcd(a: int, b: int):
    # returns (x, y, g) where a*x+b*y= g = gcd(a,b)
    if b ==0:
        return 1,0,a
    x1,y1,g= egcd(b, a % b)
    return y1, x1 - (a // b)* y1, g


def modinv(e: int, phi: int) -> int:
    x, _, g = egcd(e, phi)
    if g != 1:
        raise ValueError("Can't find modular inverse for this e.")
    return x % phi


def make_keys(p: int, q: int, e: int = 17):
    if not is_prime(p) or not is_prime(q):
        raise ValueError("p and q must be prime.")
    if p == q:
        raise ValueError("p and q must be different.")

    n = p * q
    phi = (p - 1) * (q - 1)

    # if e is not ok, pick a small odd e that works
    if e <= 1 or e >= phi or gcd(e, phi) != 1:
        e = 3
        while e < phi and gcd(e, phi) != 1:
            e += 2

    d = modinv(e, phi)
    return (e, n), (d, n), phi


def encrypt_message(msg: str, public_key):
    e, n = public_key
    out = []

    for ch in msg:
        m = ord(ch)  # char -> number
        if m >= n:
            raise ValueError("n is too small. Use bigger primes.")
        out.append(pow(m, e, n))

    return out


def decrypt_message(cipher_list, private_key):
    d, n = private_key
    chars = []

    for c in cipher_list:
        m = pow(c, d, n)
        chars.append(chr(m))

    return "".join(chars)


def read_int(prompt: str, default: int) -> int:
    s = input(prompt).strip()
    if not s:
        return default
    return int(s)


def main():
    print("RSA Simulation (Bahaa -> Omar)\n")

    # Omar creates the keys
    try:
        p = read_int("Enter p (prime): ", 61)
        q = read_int("Enter q (prime): ", 53)
    except ValueError:
        print("Please enter valid number.")
        return

    try:
        public_key, private_key, phi = make_keys(p, q, e=17)
    except ValueError as ex:
        print("Key error:", ex)
        return

    e, n = public_key
    d, _ = private_key

    print("\n--- Omar's side (key generation) ---")
    print("p =", p, " q =", q)
    print("n = p*q =", n)
    print("phi =", phi)
    print("Public key  (e, n) =", public_key)
    print("Private key (d, n) =", private_key)
    print("\nOmar gives Bahaa the PUBLIC key only.\n")

    # Bahaa sends message
    msg = input("Bahaa message: ").strip()
    if not msg:
        msg = "hello"

    print("\n--- Bahaa encrypts using Omar's PUBLIC key ---")
    try:
        cipher = encrypt_message(msg, public_key)
    except ValueError as ex:
        print("Encryption error:", ex)
        print("Tip: try bigger p and q, or keep the message short.")
        return

    print("Ciphertext:", cipher)

    # Omar decrypts
    print("\n--- Omar decrypts using his PRIVATE key ---")
    plain = decrypt_message(cipher, private_key)
    print("Decrypted message:", plain)

    print("\nDone.")


if __name__ == "__main__":
    main()
