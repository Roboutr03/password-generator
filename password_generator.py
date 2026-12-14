"""Generator password acak aman: python3 password_generator.py 16"""
import secrets, string, sys
def buat(panjang=16):
    if panjang<8: raise ValueError("Minimal 8 karakter")
    abjad=string.ascii_letters+string.digits+"!@#$%^&*"
    while True:
        pw="".join(secrets.choice(abjad) for _ in range(panjang))
        if any(c.islower() for c in pw) and any(c.isupper() for c in pw) and any(c.isdigit() for c in pw): return pw
if __name__=="__main__": print(buat(int(sys.argv[1]) if len(sys.argv)>1 else 16))
