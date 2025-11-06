from hashlib import sha256
from secp256k1lab.secp256k1 import G, GE

def merklemroot(hashList):
    if len(hashList) == 1:
        return hashList[0]
    newHashList = []
    for i in range(0, len(hashList)-1, 2):
        newHashList.append(sha256(hashList[i], hashList[i+1]))
    if len(hashList) % 2 == 1: 
        newHashList.append(sha256(hashList[-1], hashList[-1]))
    return merklemroot(newHashList)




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
    def __init__(self,K, k):
        x = b'Ultrasecret'
        self.C == self.k * hash_to_curve(x)
        self.K = K
        self.k = k
    
    def validate_cashu(self, C, x, r):
        if C == self.k*hash_to_curve(x):
            return True
        else:
            return False
    def validate_merkle_of_payments(x, C, hash_proof,public_key_first_user, public_key_last_user):
        nodles = {
            Alice = "hash1";
            Bob = "hash2";
            Carol = "hash3";
            David = "hash4"
            }
        token = sha256(x + C)
        if hash_proof == :
            True
        else:
            False