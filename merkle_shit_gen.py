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


def manage_token(token, hash_val, proofs):
    z = f"{z_element_generator(token, hash_val, proofs)}"
    new_hash = hashlib.sha256(z.encode() + proofs[-1].encode()).hexdigest()
    proofs.append(new_hash)
    return new_hash, proofs, z


class Person:
    def __init__(self, name):
        self.name = name
        self.token = None
        self.hash = None
        self.proofs = None
        self.z_value = None
    
    def receive_token(self, token, hash_val, proofs):
        self.token = token
        self.hash = hash_val
        self.proofs = proofs.copy()
        print(f"\n{self.name} recebeu token")
        print(f"hash: {self.hash}")
    
    def transfer_token(self):
        new_hash, updated_proofs, z = manage_token(self.token, self.hash, self.proofs)
        self.hash = new_hash
        self.proofs = updated_proofs
        self.z_value = z
        print(f"{self.name} processou - z: {z[:40]}... | novo hash: {new_hash}")
        return self.token, self.hash, self.proofs


def simulate_token_transfer():
    pessoas = [
        Person("Alice"),
        Person("Bob"),
        Person("Carol"),
        Person("David"),
        Person("Eve")
    ]
    
    token_inicial = "token_secreto_xyz"
    hash_inicial = "hash_genesis_block"
    proofs_iniciais = ["439e459681c39e5c9cf20a53b4163641b94f5d9396871392143640229f38ee2f"]
    
    current_token = token_inicial
    current_hash = hash_inicial
    current_proofs = proofs_iniciais
    
    for i, pessoa in enumerate(pessoas):
        pessoa.receive_token(current_token, current_hash, current_proofs)
        
        if i < len(pessoas) - 1:
            current_token, current_hash, current_proofs = pessoa.transfer_token()
        else:
            pessoa.transfer_token()
    
    print(f"{current_proofs}")


if __name__ == "__main__":
    simulate_token_transfer()