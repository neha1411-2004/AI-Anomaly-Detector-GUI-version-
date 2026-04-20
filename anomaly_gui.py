import tkinter as tk
import numpy as np
from sklearn.ensemble import IsolationForest

# Training data
data = np.array([
    [10, 20],
    [11, 22],
    [9, 18],
    [10, 21],
    [50, 200]
])

model = IsolationForest(contamination=0.2)
model.fit(data)

def check_anomaly():
    try:
        login_time = int(entry1.get())
        requests = int(entry2.get())

        test = np.array([[login_time, requests]])
        prediction = model.predict(test)

        if prediction[0] == -1:
            result_label.config(text="⚠️ Anomaly Detected", fg="red")
        else:
            result_label.config(text="✅ Normal Activity", fg="green")

    except:
        result_label.config(text="Enter valid numbers", fg="orange")

# GUI
root = tk.Tk()
root.title("🛡️ AI Anomaly Detector")
root.geometry("400x300")

tk.Label(root, text="Login Time:", font=("Arial", 12)).pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Number of Requests:", font=("Arial", 12)).pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Check Activity", command=check_anomaly).pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()