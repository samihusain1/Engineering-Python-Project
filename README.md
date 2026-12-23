# Hydraulic System Simulator
### Engineering Python Project

## 1. Project Overview

The Hydraulic System Simulator is an engineering application developed using Python. It is based on Pascal's Law and calculates the output force in a hydraulic system consisting of two connected pistons with different areas.

## 2. Engineering Problem

This project belongs to Mechanical Engineering and focuses on hydraulic systems.

The program calculates the output force produced by a hydraulic piston when an input force is applied to another piston.

### Program Inputs
- Input force (N).
- Input piston area (cm²).
- Output piston area (cm²).

### Program Outputs
- Hydraulic pressure (Pa).
- Output force (N).

## 3. Mathematical Method

The program uses Pascal's Law:

P1 = P2

F1 / A1 = F2 / A2

Therefore:

F2 = (F1 × A2) / A1

The piston areas are converted from cm² to m² before calculating pressure.

Pressure is calculated using:

P = F1 / A1

## 4. How the Program Works

1. The user selects the calculation option.
2. The program requests the input piston area.
3. The user enters the output piston area.
4. The user enters the applied input force.
5. The program validates all inputs.
6. The program calculates hydraulic pressure and output force.
7. The results are displayed with their units.

## 5. Actual Program Execution

The following examples show the program inputs and expected outputs.

### Example 1

**User Inputs:**

```text
Choose an option (1 or 2): 1
Enter input piston area (cm^2): 2
Enter output piston area (cm^2): 10
Enter applied input force (N): 20
```

**Program Output:**

```text
========== CALCULATION RESULTS ==========
Input force:        20.00 N
Input piston area:  2.000000 cm^2
Output piston area: 10.000000 cm^2
Hydraulic pressure: 100000.00 Pa
Output force:       100.00 N

The output force is greater than the input force.
=========================================
```

**Expected Results:**
- Hydraulic pressure = 100,000 Pa
- Output force = 100 N

### Example 2

**User Inputs:**

```text
Choose an option (1 or 2): 1
Enter input piston area (cm^2): 5
Enter output piston area (cm^2): 15
Enter applied input force (N): 50
```

**Program Output:**

```text
========== CALCULATION RESULTS ==========
Input force:        50.00 N
Input piston area:  5.000000 cm^2
Output piston area: 15.000000 cm^2
Hydraulic pressure: 100000.00 Pa
Output force:       150.00 N

The output force is greater than the input force.
=========================================
```

**Expected Results:**
- Hydraulic pressure = 100,000 Pa
- Output force = 150 N

Both examples match the expected mathematical results.

## 6. Input Validation

The program handles invalid inputs by:

- Rejecting negative and zero values.
- Rejecting non-numerical inputs.
- Rejecting infinite and NaN values.
- Rejecting piston areas below the minimum allowed value.
- Rejecting values above the defined limits.

## 7. Assumptions and Limitations

The program assumes:

- The hydraulic fluid is incompressible.
- Pressure is transmitted equally throughout the fluid.
- There are no energy losses due to friction or leakage.
- The pistons operate under ideal conditions.

The program does not account for friction, mechanical losses, fluid viscosity, or leakage.

The model represents an ideal hydraulic system and is intended for educational engineering calculations.

## 8. How to Run the Program

Python 3 is required.

Run the following command:

```bash
python hydraulic_simulator.py
```

Select option 1 to calculate the output force or option 2 to exit.

## 9. Technologies Used

- Python 3
- Math module

## 10. Project Files

- `hydraulic_simulator.py` – Main program containing the hydraulic calculations and input validation.
- `README.md` – Project description, mathematical method, examples, and limitations.
- `.gitignore` – Specifies files excluded from Git tracking.
