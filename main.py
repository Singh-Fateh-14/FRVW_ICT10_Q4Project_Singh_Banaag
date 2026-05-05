from pyscript import display, document
import numpy as np 
import matplotlib.pyplot as plt 

# Data setup
absence_counts = [0, 0, 0, 0, 0]
weekdays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']

def submit_attendance(e):
    # Link to UI elements
    day_choice = document.getElementById("day-select").value
    input_value = document.getElementById("absences").value
    
    if not input_value:
        return
        
    # Map the selected day to the list index
    full_day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    idx = full_day_names.index(day_choice)
    absence_counts[idx] = int(input_value)
    
    # Plotting the graph
    plt.clf()
    plt.figure(figsize=(7, 4))
    plt.plot(weekdays, absence_counts, marker='o', color='black', linewidth=2)
    
    # Text styling
    plt.title('Weekly Absence Record', fontname='Times New Roman', fontsize=14, fontweight='bold')
    plt.xlabel('Days of the Week', fontname='Times New Roman')
    plt.ylabel('Absence Count', fontname='Times New Roman')
    
    plt.grid(True, linestyle=':', alpha=0.6)
    
    # Display logic
    target_div = document.getElementById("plot-area")
    target_div.innerHTML = "" 
    display(plt, target="plot-area")