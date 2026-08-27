from ecm_battery import ECMBattery


battery = ECMBattery(
    capacity_ah=100,
    initial_soc=50,
)


print("Initial State")
print("-----------------------------")
print(f"SOC                : {battery.get_soc():.2f}%")
print(f"OCV                : {battery.get_ocv():.4f} V")
print(f"Terminal Voltage   : {battery.get_terminal_voltage():.4f} V")
print(f"Polarization Volt. : {battery.get_polarization_voltage():.4f} V")


print("\nAfter Discharge")
print("-----------------------------")

voltage = battery.update(
    current=10,
    timestep=1,
)

print(f"SOC                : {battery.get_soc():.2f}%")
print(f"OCV                : {battery.get_ocv():.4f} V")
print(f"Terminal Voltage   : {battery.get_terminal_voltage():.4f} V")
print(f"Polarization Volt. : {battery.get_polarization_voltage():.4f} V")