
import math


# Maximum allowed input values
MAX_AREA = 1_000_000       # cm^2
MAX_FORCE = 1_000_000_000  # N


def get_positive_number(message, unit, maximum):
    """Read and validate a positive numerical input."""

    while True:
        try:
            value = float(input(f"{message} ({unit}): "))

            if not math.isfinite(value):
                print("Error: Please enter a valid finite number.")
            elif value <= 0:
                print("Error: Value must be greater than zero.")
            elif value > maximum:
                print(f"Error: Maximum allowed value is {maximum} {unit}.")
            else:
                return value

        except ValueError:
            print("Error: Please enter a numerical value.")


def calculate_hydraulic_result(input_force, input_area, output_area):
    """Calculate output force and pressure using Pascal's law."""

    if not all(math.isfinite(v) for v in
               [input_force, input_area, output_area]):
        raise ValueError("All values must be finite numbers.")

    if input_force <= 0 or input_area <= 0 or output_area <= 0:
        raise ValueError("All values must be greater than zero.")

    if input_force > MAX_FORCE:
        raise ValueError("Input force exceeds the allowed limit.")

    if input_area > MAX_AREA or output_area > MAX_AREA:
        raise ValueError("Piston area exceeds the allowed limit.")

    # Convert piston areas from cm^2 to m^2
    input_area_m2 = input_area * 0.0001
    output_area_m2 = output_area * 0.0001

    # Calculate hydraulic pressure in Pascals
    pressure = input_force / input_area_m2

    # Calculate output force using Pascal's law
    output_force = pressure * output_area_m2

    return pressure, output_force


def display_results(input_force, input_area, output_area,
                    pressure, output_force):
    """Display the hydraulic system calculation results."""

    print("\n========== CALCULATION RESULTS ==========")
    print(f"Input force:       {input_force:.2f} N")
    print(f"Input piston area: {input_area:.2f} cm^2")
    print(f"Output piston area:{output_area:.2f} cm^2")
    print(f"Hydraulic pressure:{pressure:.2f} Pa")
    print(f"Output force:      {output_force:.2f} N")

    if output_area > input_area:
        print("\nThe output force is greater than the input force.")
    elif output_area < input_area:
        print("\nThe output force is less than the input force.")
    else:
        print("\nThe output force equals the input force.")

    print("=========================================\n")


def run_calculation():
    """Collect inputs, perform calculations, and show results."""

    print("\n--- Hydraulic System Calculator ---")

    input_area = get_positive_number(
        "Enter the input piston area", "cm^2", MAX_AREA
    )

    output_area = get_positive_number(
        "Enter the output piston area", "cm^2", MAX_AREA
    )

    input_force = get_positive_number(
        "Enter the applied input force", "N", MAX_FORCE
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
    """Run the main program menu."""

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
