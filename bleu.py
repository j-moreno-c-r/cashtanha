from hashlib import sha256

def merkleroot(hash_list):
    if len(hash_list) == 0:
        return None
    if len(hash_list) == 1:
        return hash_list[0]
    
    new_hash_list = []
    
    for i in range(0, len(hash_list) - 1, 2):
        combined = hash_list[i] + hash_list[i + 1]
        new_hash = sha256(combined)
        new_hash_list.append(new_hash)
    
    if len(hash_list) % 2 == 1:
        combined = hash_list[-1] + hash_list[-1]
        new_hash = sha256(combined)
        new_hash_list.append(new_hash)
    
    return merkleroot(new_hash_list)

merkleroot([b'adf',b'adf',b'ads'])