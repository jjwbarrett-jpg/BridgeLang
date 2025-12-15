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
import re

# --- CONFIGURATION ---
MODEL_PATH = "./sigs_translator_v2_flan"

# --- TIER CORE: THE "GOD LIST" ---
# These words are intercepted. The AI is NOT allowed to guess them.
CORE_LEXICON = {
    # System Commands
    "stop": "tc.cmd.stop",
    "halt": "tc.cmd.stop",
    "start": "tc.cmd.start",
    "run": "tc.cmd.execute",
    "execute": "tc.cmd.execute",
    "system": "tc.target.system",
    "computer": "tc.target.system",
    "agent": "tc.target.agent",
    "open": "tc.cmd.open",
    "load": "tc.cmd.open",
    "file": "tc.target.file",
    
    # Critical Modifiers
    "now": "tc.time.immediate",
    "immediately": "tc.time.immediate",
    "urgent": "tc.priority.critical",
    "critical": "tc.priority.critical",
}

def load_brain():
    print("🧠 Loading Neural Layer (T5)...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH)
    return tokenizer, model

def ai_translate(text_chunk, tokenizer, model):
    """Sends 'fuzzy' text to the AI to interpret."""
    if not text_chunk.strip(): return []
    
    input_ids = tokenizer("translate English to SIGS: " + text_chunk, return_tensors="pt").input_ids
    outputs = model.generate(input_ids, max_length=60, num_beams=3)
    raw_code = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return raw_code.split()

def main():
    print("========================================")
    print("🌉 BridgeLang v0.1 (Hybrid Interceptor)")
    print("   Layer 1: Core Keywords (Hard Logic)")
    print("   Layer 2: T5 Neural Net (Soft Logic)")
    print("========================================")
    
    tokenizer, model = load_brain()
    
    print("\n✅ System Ready. Awaiting Commands.")

    while True:
        user_input = input("\nCOMMAND > ").strip()
        if user_input.lower() in ['quit', 'exit']: break
        
        # 1. SPLIT INPUT (Simple whitespace split for the interceptor)
        words = user_input.split()
        
        final_stream = []
        ai_buffer = [] # Holds words we don't know, to send to AI later

        for word in words:
            # Clean punctuation
            clean_word = re.sub(r'[^\w]', '', word).lower()
            
            # --- THE INTERCEPTOR ---
            if clean_word in CORE_LEXICON:
                # A. Flush the buffer if we have pending words
                if ai_buffer:
                    chunk = " ".join(ai_buffer)
                    ai_tokens = ai_translate(chunk, tokenizer, model)
                    final_stream.extend(ai_tokens)
                    ai_buffer = [] # Clear buffer
                
                # B. Add the Hard Coded Core Token
                core_token = CORE_LEXICON[clean_word]
                final_stream.append(f"[{core_token}]")
                # (Optional: Visual indicator that this was intercepted)
                # print(f"   -> Intercepted '{word}' as {core_token}")
                
            else:
                # C. Not a keyword? Add to buffer for the AI.
                ai_buffer.append(word)

        # 2. FLUSH REMAINING BUFFER
        if ai_buffer:
            chunk = " ".join(ai_buffer)
            ai_tokens = ai_translate(chunk, tokenizer, model)
            final_stream.extend(ai_tokens)

        # 3. OUTPUT RESULT
        print(f"RESULT > {' '.join(final_stream)}")

if __name__ == "__main__":
    main()