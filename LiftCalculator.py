air_density = 1.225

velocity = float(input("Enter velocity (m/s): "))
wing_area = float(input("Enter wing area (m^2): "))
lift_coefficient = float(input("Enter lift coefficient: "))

lift = 0.5 * air_density * velocity**2 * wing_area * lift_coefficient

print(f"\nEstimated Lift Force: {round(lift,2)} N")