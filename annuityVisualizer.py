import matplotlib.pyplot as plt


def plot_values(values):
	"""Plot values from an annuity function against the number of periods."""
	periods = range(1, len(values) + 1)
	plt.plot(periods, values)
	plt.xlabel("number of periods")
	plt.ylabel("value")
	plt.show()
