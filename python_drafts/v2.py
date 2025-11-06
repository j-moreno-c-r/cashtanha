from hashlib import sha256
from secp256k1lab.secp256k1 import G, GE

def hash_to_curve(secret_msg: bytes):
    DOMAIN_SEPARATOR = b"Secp256k1_HashToCurve_Cashu_"
    msg_hash = sha256(DOMAIN_SEPARATOR + secret_msg).digest()
    counter = 0
    while counter < 2**16:
        Y = sha256(msg_hash + counter.to_bytes(4, 'little')).digest()
        try:
            return GE.from_bytes_compressed(b'\x02' + Y)
        except:
            counter += 1

class LockScript:
    def __init__(self, C, K, k):
        self.C = C
        self.K = K
        self.k = k
    
    def unlock(self, C, x, r):
        if C == self.k * hash_to_curve(x):
            return True
        else:
            return False


# k its a consensus public value for this protocol
k = 0x123
K = k*G 
x = b'Alice secret'
print("Bob generate a secret:", x)
Y = hash_to_curve(x)    
r = b'random blind factor'
B_ = Y+(r*G)
C_ = k*B_ 
C = C_ - r*k
locking_alice = LockScript(
    C=C_ -r*k,
    K=K,
    k=k,
)
print("Alices send to bob only the blind factor r")

resultado:bool = LockScript.unlock(
    self= locking_alice,
    x = x,
    r = r 
)
print("Bob unlock the script with the x and r")
print(resultado)
