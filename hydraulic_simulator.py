
import math

# Input limits
MIN_AREA = 0.000001
MAX_AREA = 1_000_000
MAX_FORCE = 1_000_000_000


def get_positive_number(message, unit, maximum, minimum=0):
    """Read and validate a positive numerical input."""

    while True:
        try:
            value = float(input(f"{message} ({unit}): "))

            if not math.isfinite(value):
                print("Error: Enter a finite number.")

            elif value <= 0 or value < minimum:
                print(f"Error: Value must be at least {minimum} {unit}.")

            elif value > maximum:
                print(f"Error: Maximum allowed value is {maximum} {unit}.")

            else:
                return value

        except ValueError:
            print("Error: Please enter a numerical value.")


def calculate_hydraulic_result(input_force, input_area, output_area):
    """Calculate pressure and output force using Pascal's law."""

    values = [input_force, input_area, output_area]

    if not all(math.isfinite(v) for v in values):
        raise ValueError("All values must be finite.")

    if input_force <= 0:
        raise ValueError("Input force must be greater than zero.")

    if input_area < MIN_AREA or output_area < MIN_AREA:
        raise ValueError("Piston areas must be at least the minimum allowed value.")

    if input_force > MAX_FORCE:
        raise ValueError("Input force exceeds the allowed limit.")

    if input_area > MAX_AREA or output_area > MAX_AREA:
        raise ValueError("Piston area exceeds the allowed limit.")

    # Convert areas from cm^2 to m^2
    input_area_m2 = input_area * 0.0001
    output_area_m2 = output_area * 0.0001

    # Calculate hydraulic pressure
    pressure = input_force / input_area_m2

    # Calculate output force using Pascal's law
    output_force = pressure * output_area_m2

    if not math.isfinite(pressure) or not math.isfinite(output_force):
        raise ValueError("Calculated result is outside numerical limits.")

    return pressure, output_force


def display_results(input_force, input_area, output_area,
                    pressure, output_force):
    """Display hydraulic calculation results."""

    print("\n========== CALCULATION RESULTS ==========")
    print(f"Input force:        {input_force:.2f} N")
    print(f"Input piston area:  {input_area:.6f} cm^2")
    print(f"Output piston area: {output_area:.6f} cm^2")
    print(f"Hydraulic pressure: {pressure:.2f} Pa")
    print(f"Output force:       {output_force:.2f} N")

    if output_area > input_area:
        print("\nThe output force is greater than the input force.")
    elif output_area < input_area:
        print("\nThe output force is less than the input force.")
    else:
        print("\nThe output force equals the input force.")

    print("=========================================\n")


def run_calculation():
    """Collect inputs and perform the hydraulic calculation."""

    print("\n--- Hydraulic System Calculator ---")

    input_area = get_positive_number(
        "Enter input piston area", "cm^2", MAX_AREA, MIN_AREA
    )

    output_area = get_positive_number(
        "Enter output piston area", "cm^2", MAX_AREA, MIN_AREA
    )

    input_force = get_positive_number(
        "Enter applied input force", "N", MAX_FORCE
    )

    try:
        pressure, output_force = calculate_hydraulic_result(
            input_force, input_area, output_area
        )

        display_results(
            input_force, input_area, output_area,
            pressure, output_force
        )

    except ValueError as error:
        print(f"Calculation error: {error}")


def main():
    """Display the main menu and control the program."""

    print("=========================================")
    print("       HYDRAULIC SYSTEM SIMULATOR")
    print("=========================================")

    while True:
        print("\n1. Calculate output force")
        print("2. Exit")

        choice = input("Choose an option (1 or 2): ").strip()

        if choice == "1":
            run_calculation()

        elif choice == "2":
            print("\nThank you for using the simulator!")
            break

        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
