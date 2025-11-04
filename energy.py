def visualize_user_defined_load():
    consumption_data = [
        0.5, 0.45, 0.4, 0.4, 0.5, 
        1.2, 1.8, 1.1, 0.8, 0.7, 
        0.6, 0.6, 0.7, 0.8, 0.9, 
        1.5, 2.5, 3.2, 2.8, 2.0, 
        1.5, 1.0, 0.7, 0.6       
    ]

    while True:
        try:
            threshold = float(input("\nEnter your CRITICAL hourly consumption threshold (in kWh, e.g., 2.0): "))
            if threshold > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print(f"\n⚡ Energy Load Profile | Critical Threshold: {threshold:.2f} kWh")
    print("----------------------------------------------------------------")
    print("Key: [X] = Critical Hour | [#] = Normal Hour")
    print("----------------------------------------------------------------")
    max_consumption = max(consumption_data)
    
    critical_hours_count = 0
    
    for hour, consumption in enumerate(consumption_data):
        bar_length = int((consumption / max_consumption) * 30) 
        bar = ''
        if consumption >= threshold:
            marker = 'X'
            critical_hours_count += 1
        else:
            marker = '#'
        bar = marker * bar_length
        hour_label = f"{hour:02d}:00" 
        print(f"| {hour_label} | {consumption:.2f} kWh | {bar}")

    print("----------------------------------------------------------------")
    print(f"\nSUMMARY: {critical_hours_count} hours exceeded your critical threshold of {threshold:.2f} kWh.")
    print("Actionable Tip: Focus on shifting or reducing appliance use during those critical hours.")

if __name__ == "__main__":
    visualize_user_defined_load()