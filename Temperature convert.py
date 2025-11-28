import json, os
from datetime import datetime

c_to_f = lambda c: (c * 9/5) + 32
f_to_c = lambda f: (f - 32) * 5/9
c_to_k = lambda c: c + 273.15
k_to_c = lambda k: k - 273.15

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "temp_history.json")

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            return json.load(open(HISTORY_FILE, encoding="utf-8"))
        except:
            pass
    return []

def save_history(records):
    try:
        json.dump(records, open(HISTORY_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    except:
        pass

def add_record(input_val, input_unit, output_val, output_unit):
    records = load_history()
    records.append({
        "time": datetime.utcnow().isoformat() + "Z",
        "input": {"value": input_val, "unit": input_unit},
        "output": {"value": output_val, "unit": output_unit}
    })
    save_history(records)

def show_history():
    records = load_history()
    if not records:
        print("No history found.")
        return
    print("\n--- TEMPERATURE HISTORY ---")
    for i, r in enumerate(records, 1):
        inp, out = r.get("input", {}), r.get("output", {})
        iv = f"{float(inp.get('value', 0)):.2f}"
        ov = f"{float(out.get('value', 0)):.2f}"
        print(f"{i}. {r.get('time', '?')} — {iv} {inp.get('unit')} = {ov} {out.get('unit')}")

menu = {
    "1": ("Celsius → Fahrenheit", lambda c: (c, "°C", c_to_f(c), "°F")),
    "2": ("Fahrenheit → Celsius", lambda f: (f, "°F", f_to_c(f), "°C")),
    "3": ("Celsius → Kelvin", lambda c: (c, "°C", c_to_k(c), "K")),
    "4": ("Kelvin → Celsius", lambda k: (k, "K", k_to_c(k), "°C")),
}

while True:
    print("\n--- TEMPERATURE CONVERTER ---")
    for k, (desc, _) in menu.items():
        print(f"{k}. {desc}")
    print("5. Show history")
    print("6. Exit")

    choice = input("Choose: ")

    if choice in menu:
        prompt = "Enter Kelvin: " if choice == "4" else "Enter °C: " if choice in ("1", "3") else "Enter °F: "
        try:
            val = float(input(prompt))
            inp_val, inp_unit, out_val, out_unit = menu[choice][1](val)
            print(f"{inp_val}{inp_unit} = {out_val:.2f}{out_unit}")
            add_record(inp_val, inp_unit, out_val, out_unit)
        except:
            print("Invalid number.")
    elif choice == "5":
        show_history()
    elif choice == "6":
        print("Thank you for using Temperature Converter, please come again!")
        break
    else:
        print("Invalid option.")