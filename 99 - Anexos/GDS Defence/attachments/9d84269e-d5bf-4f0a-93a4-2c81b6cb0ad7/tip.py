def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    d_w = d.replace("$", "")
    return float(d_w)

def percent_to_float(p):
    p_w = p.replace("%", "")
    p_w = float(p_w) / 100
    return float(p_w)

main()

