/*
Mint Bob publishes public key K = kG
Alice picks secret x and computes Y = hash_to_curve(x)
Alice sends to Bob: B_ = Y + rG with r being a random blinding factor (blinding)
Bob sends back to Alice blinded key: C_ = kB_ (these two steps are the DH key exchange) (signing)
Alice can calculate the unblinded key as C_ - rK = kY + krG - krG = kY = C (unblinding)
Alice can take the pair (x, C) as a token and can send it to Carol.
Carol can send (x, C) to Bob who then checks that k*hash_to_curve(x) == C (verification)
 */
use std::io::{self, Write};
use std::str;
use sha2::{Sha256, Digest};

#[derive(Debug)]
struct Token {
    x_element: String,
    hash: [u8; 32],
}

fn receive(x_element: &str, hash: &str) -> String {
    format!("Token received!\n  Secret: {}\n  Proof: {}", x_element, hash)
}

fn pay<'a>(x_element: &'a str, given_hash: &[u8; 32]) -> (&'a str, [u8; 32]) {
    let random_fuckin_k_element: &[u8; 35] = b"super secret shit taken from my ass";
    let mut hasher = Sha256::new();
    hasher.update(random_fuckin_k_element);
    hasher.update(given_hash);
    let proof = hasher.finalize();
    
    let proof_array: [u8; 32] = proof.into();
    (x_element, proof_array)
}

fn verify(x_element: &str, proof: &[u8; 32]) -> bool {
    // Simulate mint verification
    let hash = Sha256::digest(x_element.as_bytes());
    let hash_array: [u8; 32] = hash.into();
    
    let (_, expected_proof) = pay(x_element, &hash_array);
    
    proof == &expected_proof
}

fn print_separator() {
    println!("=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=:=");
}

fn print_menu() {
    println!("\n╔════════════════════════════════════╗");
    println!("║    CASHU TOKEN SIMULATOR           ║");
    println!("╚════════════════════════════════════╝");
    println!("1. Receive a new token");
    println!("2. View current token");
    println!("3. Spend token (generate proof)");
    println!("4. Verify token");
    println!("5. Exit");
    print!("\nSelect option: ");
    io::stdout().flush().unwrap();
}

fn main() {
    println!("\n🪙 Welcome to Cashu Token Simulator!");
    print_separator();
    
    let mut current_token: Option<Token> = None;
    
    loop {
        print_menu();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).expect("Failed to read line");
        
        let choice = input.trim();
        
        match choice {
            "1" => {
                print_separator();
                println!("📥 RECEIVING NEW TOKEN");
                print_separator();
                
                print!("Enter secret x element (or press Enter for default): ");
                io::stdout().flush().unwrap();
                let mut x_input = String::new();
                io::stdin().read_line(&mut x_input).expect("Failed to read");
                
                let x = if x_input.trim().is_empty() {
                    "a secret x element provided from the mainnet shit".to_string()
                } else {
                    x_input.trim().to_string()
                };
                
                let hash = Sha256::digest(x.as_bytes());
                let hash_array: [u8; 32] = hash.into();
                let hash_hex = hash_array.iter().map(|b| format!("{:02x}", b)).collect::<String>();
                
                println!("\n{}", receive(&x, &hash_hex));
                
                current_token = Some(Token {
                    x_element: x,
                    hash: hash_array,
                });
                
                println!("✅ Token stored successfully!");
            }
            
            "2" => {
                print_separator();
                println!("👁️  VIEW CURRENT TOKEN");
                print_separator();
                
                match &current_token {
                    Some(token) => {
                        let hash_hex = token.hash.iter().map(|b| format!("{:02x}", b)).collect::<String>();
                        println!("Secret (x): {}", token.x_element);
                        println!("Hash: {}", hash_hex);
                    }
                    None => {
                        println!("❌ No token available. Please receive a token first.");
                    }
                }
            }
            
            "3" => {
                print_separator();
                println!("💸 SPENDING TOKEN");
                print_separator();
                
                match &current_token {
                    Some(token) => {
                        let (x, proof) = pay(&token.x_element, &token.hash);
                        let proof_hex = proof.iter().map(|b| format!("{:02x}", b)).collect::<String>();
                        
                        println!("Sending payment...");
                        println!("  Secret (x): {}", x);
                        println!("  Proof: {}", proof_hex);
                        println!("✅ Payment sent!");
                    }
                    None => {
                        println!("❌ No token available. Please receive a token first.");
                    }
                }
            }
            
            "4" => {
                print_separator();
                println!("🔍 VERIFYING TOKEN");
                print_separator();
                
                match &current_token {
                    Some(token) => {
                        let (_, proof) = pay(&token.x_element, &token.hash);
                        
                        if verify(&token.x_element, &proof) {
                            println!("✅ Token is VALID!");
                            println!("The mint confirms this token is legitimate.");
                        } else {
                            println!("❌ Token is INVALID!");
                            println!("The mint rejects this token.");
                        }
                    }
                    None => {
                        println!("❌ No token available. Please receive a token first.");
                    }
                }
            }
            
            "5" => {
                println!("\n👋 Thanks for using Cashu Token Simulator!");
                break;
            }
            
            _ => {
                println!("❌ Invalid option. Please select 1-5.");
            }
        }
        
        println!();
    }
}