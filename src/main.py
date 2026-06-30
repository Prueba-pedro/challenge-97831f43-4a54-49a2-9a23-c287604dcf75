def validate_input(amount, rate):
    if not (1 <= amount <= 100000):
        raise ValueError("El monto del préstamo debe estar entre $1 y $100,000.")
    if not (0 <= rate <= 20):
        raise ValueError("La tasa de interés debe estar entre 0% y 20%.")

def calculate_simple_interest(amount, rate, time=1):
    rate_decimal = rate / 100
    interest = amount * rate_decimal * time
    return interest

def main():
    try:
        amount = float(input("Ingrese el monto del préstamo: "))
        rate = float(input("Ingrese la tasa de interés (%): "))
        validate_input(amount, rate)
        interest = calculate_simple_interest(amount, rate)
        print(f"El interés simple para un préstamo de ${amount} a una tasa de {rate}% es: ${interest}")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()