#!/usr/bin/env python3
# Copyright 2025 Jaccob Barrett
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
# http://www.apache.org/licenses/LICENSE-2.0

"""
BridgeLang Executor
-------------------
Part of the BridgeLang Hybrid NLU Architecture.
This module handles the deterministic execution of SIGS codes.
"""

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import pandas as pd
import os

MODEL_PATH = "./sigs_translator_v2_flan"
LEXICON_FILE = "../Data/SIGS_2.0_Master_Lexicon.csv"

def load_lexicon():
    if not os.path.exists(LEXICON_FILE): return {}
    df = pd.read_csv(LEXICON_FILE)
    lookup = {}
    for _, row in df.iterrows():
        token = row['wire_token']
        label = row['label']
        meaning = str(row['meaning'])[:50] + "..." if pd.notna(row['meaning']) else ""
        lookup[token] = f"{label} | {meaning}"
    return lookup

def main():
    print(f"⏳ Loading Brain from {MODEL_PATH}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH)
    lexicon = load_lexicon()
    print("✅ Model Loaded!")

    while True:
        input_text = input("\nEnter English: ")
        if input_text.lower() in ['quit', 'exit']: break
        
        input_ids = tokenizer("translate English to SIGS: " + input_text, return_tensors="pt").input_ids
        
        outputs = model.generate(
            input_ids, 
            max_length=60,  # <--- CHANGED FROM 20 TO 60
            num_beams=5, 
            num_return_sequences=3,
            early_stopping=True
        )

        print("\n🤔 Top 3 Guesses:")
        for i, output in enumerate(outputs):
            code = tokenizer.decode(output, skip_special_tokens=True)
            parts = code.split()
            decoded_parts = []
            for part in parts:
                clean_part = part.strip('.,')
                definition = lexicon.get(clean_part, "Unknown Token")
                decoded_parts.append(f"[{definition}]")
            
            explanation = " + ".join(decoded_parts)
            print(f"   {i+1}: {code}")
            print(f"      👉 {explanation}")

if __name__ == "__main__":
    main()