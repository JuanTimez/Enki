import hashlib
import json
import time


class EnkiBlockchain:
    def __init__(self,authorized_stakeholders ):
        self.chain = []
        self.pending_steps = []
        self.authorized_stakeholders = authorized_stakeholders  # e.g., a list or set of IDs
        # Genesis Block
        self.create_block("0")

    def hash_block(self, block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def create_block(self, previous_hash):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time.time(),
            'steps': self.pending_steps,
            'previous_hash': previous_hash
        }
        self.pending_steps = []
        self.chain.append(block)
        return block

    def add_supply_step(self, stakeholder_id, location, carbon_kg, description):
        # Step 1: Check if authorized
        if stakeholder_id not in self.authorized_stakeholders:
            print("ACCESS DENIED: Unauthorized stakeholder!")
            return False

        # Step 2: Build the step dictionary
        step_data = {
            "stakeholder_id": stakeholder_id,
            "location": location,
            "carbon_kg": carbon_kg,
            "description": description
        }

        # Step 3: Add to queue & return success
        self.pending_steps.append(step_data)
        print("Success! Supply step added to pending queue")
        return True

    def validate_chain(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Check if the stored previous_hash DOES NOT EQUAL the recalculated hash:
            if current_block['previous_hash'] != self.hash_block(previous_block):
                print(f" ALERT: Tampering detected at Block {i}!")
                return False

        print("Blockchain data is valid and secure!")
        return True


# RUN TEST

def main():
    # Setup authorized stakeholders whitelist
    whitelist = ["MINE_001", "REFINERY_002", "FACTORY_003", "STORE_004"]
    enki = EnkiBlockchain(whitelist)

    while True:
        print("\n==========================================")
        print("  ENKI SMARTPHONE SUPPLY CHAIN LEDGER")
        print("==========================================")
        print("1. Log Supply Step")
        print("2. Mine Block (Seal Pending Steps)")
        print("3. View Entire Blockchain")
        print("4. Validate Ledger Security")
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ")

        if choice == "1":
            print("\n--- Log New Supply Step ---")
            s_id = input("Stakeholder ID (e.g. MINE_001): ")
            loc = input("Location / Coordinates: ")
            try:
                carbon = float(input("Carbon Footprint/Offset (kg): "))
            except ValueError:
                print("Invalid number entered for carbon! Action cancelled.")
                continue
            desc = input("Step Description: ")

            enki.add_supply_step(s_id, loc, carbon, desc)

        elif choice == "2":
            if not enki.pending_steps:
                print("No pending steps to mine!")
            else:
                prev_hash = enki.hash_block(enki.chain[-1])
                new_block = enki.create_block(prev_hash)
                print(f" Block #{new_block['index']} mined and sealed!")

        elif choice == "3":
            print("\n--- FULL LEDGER ---")
            print(json.dumps(enki.chain, indent=2))

        elif choice == "4":
            enki.validate_chain()

        elif choice == "5":
            print("\nExiting Enki system. Goodbye!")
            break
        else:
            print("\nInvalid choice, please select 1-5.")


if __name__ == "__main__":
    main()