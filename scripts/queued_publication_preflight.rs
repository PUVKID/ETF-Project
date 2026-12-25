//! Decide whether there are any unpublished local queue IDs.
use std::collections::HashSet;
use std::io::{self, Read};
use std::process::ExitCode;

fn has_pending(input: &str) -> Option<bool> {
    // Python sends JSON-encoded strings, one per line, with a blank separator.
    let (published, queued) = input.split_once("\n\n")?;
    let published: HashSet<_> = published.lines().collect();
    Some(queued.lines().any(|id| !published.contains(id)))
}

fn main() -> ExitCode {
    let mut input = String::new();
    if io::stdin().read_to_string(&mut input).is_err() {
        eprintln!("Could not read the local publication queue");
        return ExitCode::FAILURE;
    }
    match has_pending(&input) {
        Some(true) => println!("pending"),
        Some(false) => println!("empty"),
        None => {
            eprintln!("Invalid local publication queue input");
            return ExitCode::FAILURE;
        }
    }
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn checks_unpublished_ids() {
        assert_eq!(has_pending("\n\n"), Some(false));
        assert_eq!(has_pending("\"done\"\n\n\"done\"\n"), Some(false));
        assert_eq!(has_pending("\"done\"\n\n\"done\"\n\"new\"\n"), Some(true));
        assert_eq!(has_pending("\n\n\"new\"\n"), Some(true));
        assert_eq!(has_pending("no separator"), None);
    }
}
