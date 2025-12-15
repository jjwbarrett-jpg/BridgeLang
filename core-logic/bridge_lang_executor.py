import time
import sys

def execute_sigs(sigs_string):
    """
    The 'Robot Brain'. It takes raw SIGS codes and performs actions.
    """
    print(f"\n🤖 RECEIVER: Analysis of '{sigs_string}'")
    
    # Split the string into tokens
    tokens = sigs_string.split()
    
    # --- PHASE 1: PRIORITY SCAN (The "Reflexes") ---
    # We look for 'tc' (Tier Core) tokens first.
    
    for token in tokens:
        # Clean the brackets if present
        clean_token = token.strip('[]')
        
        if clean_token == "tc.cmd.stop":
            perform_emergency_stop()
            return # Stop processing immediately
            
        elif clean_token == "tc.time.immediate":
            print("   ⚡ MODIFY: Setting Priority to CRITICAL (Real-time interrupt)")

    # --- PHASE 2: STANDARD EXECUTION (The "Thought") ---
    # If no emergency stop, we process the standard actions.
    
    for token in tokens:
        clean_token = token.strip('[]')
        
        if clean_token == "tc.cmd.execute":
            print("   ⚙️  ACTION: Initializing Subprocess...")
        
        elif clean_token == "tc.target.system":
            print("   🎯 TARGET: Root System")
        
        elif clean_token == "tc.cmd.open":
            print("   📂 ACTION: Opening File System Stream...")

        elif clean_token.startswith("t1.task"):
            print(f"   🧠 AI INTENT: Processing complex task ({clean_token})...")

def perform_emergency_stop():
    print("\n🚫🚫🚫 EMERGENCY PROTOCOL ACTIVATED 🚫🚫🚫")
    print("   -> Killing all active threads...")
    time.sleep(0.5)
    print("   -> Locking input streams...")
    time.sleep(0.5)
    print("   -> SYSTEM HALTED.")

# --- MAIN LOOP ---
def main():
    print("SYSTEM: BRIDGE_LANG EXECUTOR (v0.1)")
    print("STATUS: LISTENING FOR SIGS CODES...")
    
    while True:
        # In a real app, this would come from a network socket or another script.
        # Here, we paste the output from your other script.
        sigs_input = input("\nPASTE SIGS CODE > ")
        
        if sigs_input.lower() in ['quit', 'exit']: break
        
        execute_sigs(sigs_input)

if __name__ == "__main__":
    main()