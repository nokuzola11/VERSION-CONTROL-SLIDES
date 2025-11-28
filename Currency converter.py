rates={"USD":1.0,"EUR":0.87,"ZAR":17.22}
curs=list(rates)
hist=[]

def convert_currency(a,f,t):
    return a/rates[f]*rates[t]

def display_currencies():
    for i,c in enumerate(curs,1):print(f"{i}. {c}")

def display_history():
    if not hist: print("\nNo history"); return
    print("\n--- HISTORY ---")
    for i,e in enumerate(hist,1): print(f"{i}. {e['amount']} {e['from']} = {e['result']:.2f} {e['to']}")

def convert_menu():
    while True:
        display_currencies()
        try:
            f=int(input("From (num): "))
            t=int(input("To (num): "))
            amt=float(input("Amount: "))
            if amt<0: print("Amount must be positive"); continue
            F=curs[f-1]; T=curs[t-1]
            res=convert_currency(amt,F,T)
            print(f"\n{amt} {F} = {res:.2f} {T}")
            hist.append({"amount":amt,"from":F,"to":T,"result":res})
            if input("Again? (y/n): ").lower()!="y": break
        except Exception:
            print("Invalid input")

def main_menu():
    while True:
        print("\n--- CURRENCY CONVERTER ---")
        print("1.Convert  2.History  3.Exit")
        c=input("Choose: ").strip()
        if c=="1": convert_menu()
        elif c=="2": display_history()
        elif c=="3": print("Thank you for using Currency Converter... Come back again"); break
        else: print("Invalid")

if __name__=="main_": main_menu()