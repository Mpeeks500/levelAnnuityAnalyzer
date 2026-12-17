import matplotlib.pyplot as plt


def plot_values(values, annuity_type):
	"""Plot PV or AV values against the number of periods."""
	titles = {
		"pv": "Present Value of Annuities from 1 to N Periods",
		"av": "Accumulated Value over Time",
	}
	if annuity_type not in titles:
		raise ValueError("annuity_type must be 'pv' or 'av'")

	periods = range(1, len(values) + 1)
	plt.plot(periods, values, marker="o")
	if len(values) <= 10:
		label_indices = set(range(len(values)))
	else:
		label_indices = {0, len(values) - 1}
		label_indices.update(
			round(i * (len(values) - 1) / 9)
			for i in range(1, 9)
		)
	for index, (period, value) in enumerate(zip(periods, values)):
		if index in label_indices:
			plt.annotate(f"${value:.2f}", (period, value), textcoords="offset points", xytext=(0, 5), ha="center")
	plt.xlabel("number of periods")
	plt.ylabel("value")
	plt.title(titles[annuity_type])
	plt.show()

