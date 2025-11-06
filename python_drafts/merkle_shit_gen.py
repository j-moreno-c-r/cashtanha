import hashlib

def z_element_generator(token, hash_gived, proofs):
    hasher = hashlib.sha256()    
    if isinstance(token, str):
        hasher.update(token.encode('utf-8'))
    else:
        hasher.update(token)
    
    if isinstance(hash_gived, str):
        hasher.update(hash_gived.encode('utf-8'))
    else:                                                          
        hasher.update(hash_gived)
    
    for proof in proofs:
        if isinstance(proof, str):
            hasher.update(proof.encode('utf-8'))
        else:
            hasher.update(proof)
    
    final_hash = hasher.hexdigest()
    
    z = int(final_hash, 16)
    
    return z


def manage_token(token,hash,proofs):
    z = f"{z_element_generator(token,hash,proofs)}"
    new_hash = hashlib.sha256(z.encode()+proofs[-1].encode()).hexdigest()
    proofs.append(new_hash)
    return new_hash, proofs, z


if __name__ == "__main__":
    token = "hash1_exemplo"
    hash_gived = "hash2_exemplo"
    proofs = ["proof1", "proof2", "proof3"]
    coisa1,coisa2,coisa3 =  manage_token(token,hash_gived,proofs)
    print(f"\n{coisa1}\n{coisa2}\n{coisa3}")


    