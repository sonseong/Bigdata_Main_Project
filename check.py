import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"

months = [5, 6, 7, 8, 9, 10, 11, 12]
salary = [598560, 510840, 616620, 639840, 712080, 567600, 495360, 392160]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(months, salary)
for i, p in zip(months, salary):
    ax.annotate(f"{p:,}", (i, p), textcoords="offset points",
        xytext=(0, 8), ha="center")

ax.set_title("My Salary Graph")
fig.savefig("My_salary.png")