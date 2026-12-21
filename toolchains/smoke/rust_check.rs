fn main() {
    let code = "MP01";
    let valid = code.len() == 4
        && code.starts_with("MP")
        && code[2..].chars().all(|character| character.is_ascii_digit());
    println!("Rust: {code} engineering-only={valid}");
}
