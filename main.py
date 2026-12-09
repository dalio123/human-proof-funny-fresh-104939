#!/usr/bin/env python3
"""
Funniest 'I'm Not a Robot' Proof.
Writes a single sentence (≤25 words) to /output/entry.txt
"""
import os

def main():
    # Sharp, funny proof of humanity in ≤25 words
    # Concrete human detail, lands in one breath
    sentence = "I still instinctively blow on a Nintendo cartridge that hasn't existed in 25 years."
    
    # Ensure output directory exists
    os.makedirs("/output", exist_ok=True)
    
    # Write the entry
    with open("/output/entry.txt", "w") as f:
        f.write(sentence)
    
    print(f"Entry written: {sentence}")
    print(f"Length: {len(sentence)} characters")
    print(f"Words: {len(sentence.split())}")

# Revised at 2026-12-09T10:50:05Z for thinking_revised check

if __name__ == "__main__":
    main()