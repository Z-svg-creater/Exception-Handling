# Custom Exception (User-defined)
class InsufficientBalanceError(Exception):
    """Jab account mein balance kam ho toh yeh error aayega"""
    pass

# Sample Account Data (Dictionary)
accounts = {
    "101": {"name": "Ali", "balance": 5000},
    "102": {"name": "Sara", "balance": 10000}
}
history = []

def atm_system():
    print("=== WELCOME TO PYTHON ATM SYSTEM ===")
    
    try:
        # 1. KeyError aur ValueError Check
        acc_no = input("Apna Account Number likhein (101 ya 102): ").strip()
        if acc_no not in accounts:
            raise KeyError("Yeh Account Number system mein mojood nahi hai!")
        
        user = accounts[acc_no]
        print(f"\nKhush Amdeed, {user['name']}! Aapka Balance: Rs. {user['balance']}")

        while True:
            print("\n--- MENU ---")
            print("1. Paise Nikalein (Withdraw)")
            print("2. Monthly Budget Check Karein (Division)")
            print("3. Last Transaction Dekhein (List Index)")
            print("4. Receipt File Parhein (File Handling)")
            print("5. Exit")

            try:
                choice = int(input("Option select karein (1-5): "))

                # Option 1: Custom Exception & ValueError
                if choice == 1:
                    amount = int(input("Kitne paise nikalne hain?: "))
                    if amount <= 0:
                        raise ValueError("Amount zero ya negative nahi ho sakti!")
                    if amount > user["balance"]:
                        raise InsufficientBalanceError("Aapke account mein itna balance nahi hai!")
                    
                    user["balance"] -= amount
                    history.append(f"Withdrawn: Rs. {amount}")
                    print(f"Kamyabi! Naya Balance: Rs. {user['balance']}")

                # Option 2: ZeroDivisionError
                elif choice == 2:
                    months = int(input("Apna balance kitne mahino par divide karna hai?: "))
                    monthly = user["balance"] / months
                    print(f"Aapka mahana budget: Rs. {monthly:.2f}")

                # Option 3: IndexError & TypeError
                elif choice == 3:
                    idx = int(input("Kaunsi transaction dekhni hai? (0, 1, 2...): "))
                    print("Transaction Detail:", history[idx])

                # Option 4: FileNotFoundError
                elif choice == 4:
                    with open("receipt.txt", "r") as f:
                        print(f.read())

                # Option 5: Exit
                elif choice == 5:
                    print("Shukriya! ATM band ho raha hai.")
                    break
                else:
                    print("Ghalat option! 1 se 5 ke darmiyan number likhein.")

            # --- TAMAM EXCEPTIONS KI HANDLING ---
            except ValueError as e:
                print(f"[ValueError]: Ghalat input! Sirf sahi numbers likhein. ({e})")
            except InsufficientBalanceError as e:
                print(f"[Custom Error]: {e}")
            except ZeroDivisionError:
                print("[ZeroDivisionError]: Mahino ki tadad Zero (0) nahi ho sakti!")
            except IndexError:
                print("[IndexError]: Is number par koi transaction record mojood nahi hai!")
            except FileNotFoundError:
                print("[FileNotFoundError]: 'receipt.txt' file abhi tak nahi bani!")
            except TypeError:
                print("[TypeError]: Data type ka masla aa gaya hai!")
            else:
                print("-> Operation baghair kisi error ke mukammal hua.")
            finally:
                print("-> System ready for next command.")

    except KeyError as e:
        print(f"[KeyError]: Login Failed! {e}")

# Program chalayein
atm_system()
