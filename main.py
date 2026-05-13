from pyscript import document, display
import numpy as np
import matplotlib.pyplot as plt

day = np.array(["Mon", "Tues", "Wed", "Thurs", "Fri"])
absence_counts = np.array([0, 0, 0, 0, 0])

def add(event):
    day_index = int(document.getElementById("day").value)
    new_value = int(document.getElementById("absence").value)
    absence_counts[day_index] = new_value
    plt.clf()
    plt.figure(figsize=(6, 4))
    plt.plot(
        day,
        absence_counts,
        marker='o',
        linewidth=3,
        color='#4e0a0a'
    )
    plt.title("Weekly Attendance")
    plt.xlabel("Days")
    plt.ylabel("Absences")
    display(plt, target="plot", append=False)