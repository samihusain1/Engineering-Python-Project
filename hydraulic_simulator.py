import math

# Input limits (design and validation boundaries)
MIN_AREA = 0.000001         # cm^2
MAX_AREA = 1_000_000        # cm^2
MIN_FORCE = 0.000001        # N
MAX_FORCE = 1_000_000_000   # N
CM2_TO_M2 = 0.0001          # Conversion factor from cm^2 to m^2


def get_positive_number(message, unit, maximum, minimum):
    """Read and validate a finite positive number within [minimum, maximum]."""

    while True:
        try:
            value = float(input(f"{message} ({unit}): "))

            if not math.isfinite(value):
                print("Error: Please enter a finite number (not NaN or infinity).")
            elif value <= 0:
                print("Error: Value must be greater than zero.")
            elif value < minimum:
                print(
                    f"Error: Value must be greater than zero and at least "
                    f"{minimum} {unit}."
                )
            elif value > maximum:
                print(f"Error: Maximum allowed value is {maximum} {unit}.")
            else:
                return value

        except ValueError:
            print("Error: Please enter a numerical value.")


def calculate_hydraulic_result(input_force, input_area, output_area):
    """Calculate hydraulic pressure (Pa) and output force (N) using Pascal's law."""

    values = [input_force, input_area, output_area]

    if not all(math.isfinite(v) for v in values):
        raise ValueError("All values must be finite numbers.")

    if input_force <= 0 or input_force < MIN_FORCE:
        raise ValueError(
            f"Input force must be greater than zero and at least {MIN_FORCE} N."
        )

    if input_area <= 0 or output_area <= 0:
        raise ValueError("Piston areas must be greater than zero.")

    if input_area < MIN_AREA or output_area < MIN_AREA:
        raise ValueError(
            f"Piston areas must be at least {MIN_AREA} cm^2."
        )

    if input_force > MAX_FORCE:
        raise ValueError("Input force exceeds the allowed limit.")

    if input_area > MAX_AREA or output_area > MAX_AREA:
        raise ValueError("Piston area exceeds the allowed limit.")

    # Convert piston areas from cm^2 to m^2 for SI pressure calculation
    input_area_m2 = input_area * CM2_TO_M2
    output_area_m2 = output_area * CM2_TO_M2

    # P = F1 / A1
    pressure = input_force / input_area_m2

    # F2 = P * A2
    output_force = pressure * output_area_m2

    if not math.isfinite(pressure) or not math.isfinite(output_force):
        raise ValueError("Calculated result is outside numerical limits.")

    return pressure, output_force


def display_results(input_force, input_area, output_area, pressure, output_force):
    """Display hydraulic calculation results with SI and input units."""

    input_area_m2 = input_area * CM2_TO_M2
    output_area_m2 = output_area * CM2_TO_M2

    print("\n========== CALCULATION RESULTS ==========")
    print(f"Input force:         {input_force:.2f} N")
    print(f"Input piston area:   {input_area:.6f} cm^2 ({input_area_m2:.8f} m^2)")
    print(f"Output piston area:  {output_area:.6f} cm^2 ({output_area_m2:.8f} m^2)")
    print(f"Hydraulic pressure:  {pressure:.2f} Pa")
    print(f"Output force:        {output_force:.2f} N")

    if output_area > input_area:
        print("\nThe output force is greater than the input force.")
    elif output_area < input_area:
        print("\nThe output force is less than the input force.")
    else:
        print("\nThe output force equals the input force.")

    print("=========================================\n")


def run_calculation():
    """Collect inputs, run Pascal's law calculation, and display results."""

    print("\n--- Hydraulic System Calculator ---")

    input_area = get_positive_number(
        "Enter input piston area", "cm^2", MAX_AREA, MIN_AREA
    )
    output_area = get_positive_number(
        "Enter output piston area", "cm^2", MAX_AREA, MIN_AREA
    )
    input_force = get_positive_number(
        "Enter applied input force", "N", MAX_FORCE, MIN_FORCE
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
    """Display the main menu and control the simulator loop."""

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
