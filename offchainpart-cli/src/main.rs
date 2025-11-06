/*
Mint Bob publishes public key K = kG
Alice picks secret x and computes Y = hash_to_curve(x)
Alice sends to Bob: B_ = Y + rG with r being a random blinding factor (blinding)
Bob sends back to Alice blinded key: C_ = kB_ (these two steps are the DH key exchange) (signing)
Alice can calculate the unblinded key as C_ - rK = kY + krG - krG = kY = C (unblinding)
Alice can take the pair (x, C) as a token and can send it to Carol.
Carol can send (x, C) to Bob who then checks that k*hash_to_curve(x) == C (verification)
 */
use std::str;
use sha2::{Sha256, Digest};
use schnorrkel::{Keypair,signing_context};
use rand::rngs::OsRng;



 fn receive(x_element:&str, hash:&str)-> String{
    return format!("my token is {:?} my proof that it is mine is {:?}", x_element,hash)
}


fn pay<'a>(x_element: &'a str, given_hash: &[u8; 32]) -> (&'a str, [u8; 32]) {
    let mut hasher = Sha256::new(); 
    let keypair = Keypair::generate_with(OsRng);
    
    let ctx = signing_context(b"MyAppContext");
    
    // Fixed: sign the x_element, not the string "meupau"
    let message = x_element.as_bytes();
    let signature = keypair.sign(ctx.bytes(message));
    
    // Fixed: verify with the correct message
    assert!(keypair.public.verify(ctx.bytes(message), &signature).is_ok());
    
    hasher.update(signature.to_bytes());
    hasher.update(given_hash);
    let proof = hasher.finalize();
    
    let proof_array: [u8; 32] = proof.into();
    
    (x_element, proof_array)
}

fn main() {
    print!("Simulation starts here");
    print!("\n=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:");
    print!("\n I receive a coin");
    let x = "a secret x element provided from the mainnet shit";
    let hash = Sha256::digest("given hash");
    let hash_hex = hash.iter().map(|b| format!("{:02x}", b)).collect::<String>();
    print!("\n=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:");
    print!("\n{}", receive(x, &hash_hex));
    print!("\n=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:");
    print!("now time to spend this shitcoin");
    print!("\n=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:");
    let hash_array: [u8; 32] = hash.into();
    let (x, proof) = pay("a secret x element provided from the mainnet shit", &hash_array);
    let proof_hex = proof.iter().map(|b| format!("{:02x}", b)).collect::<String>();
    print!("\nnow i sent the x {} and the proof {}", x, proof_hex)
}