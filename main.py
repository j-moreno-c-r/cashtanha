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
    def __init__(self, C_, K, k):
        self.C_ = C_
        self.K = K
        self.k = k
    
    def unlock(self, x, r):
        C = self.C_ - r * self.K
        if C == self.k * hash_to_curve(x):
            return True
        else:
            return False


# k its a consensus public value for this protocol
k = 0x123 # private key
K = k*G # public key
# Bob (Receiver)
# x = b'Hello World!' # The secret
x = b'Bobssecrete'
print("Bob generate a secret:", x)
Y = hash_to_curve(x) # hash_to_curve    
print("Bob compute and sends point Y to Alice:", Y)

# Alice (Sender)
r = int.from_bytes(b'random blind factor')
print("Alice generate a random blind factor r:", r)
B_ = Y+(r*G)
print("Alice computes B_ = Y + (r * G) to blind the Y:", B_)
C_ = k*B_
print("Alice computes C_ = k*B_ , and with that setup the lockscript", C_)
locking_alice = LockScript(
    C_=C_,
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