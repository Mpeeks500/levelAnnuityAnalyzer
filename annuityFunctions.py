# Functions for calculating the accumulated and present values of level annuities.

def level_annuity_accumulated_values(payment, number_of_periods, interest_rate):
	"""Return the accumulated value after each end-of-period payment.

	``interest_rate`` is the rate per period expressed as a decimal.
	"""
	values = []
	accumulated_value = 0

	for _ in range(number_of_periods):
		accumulated_value = accumulated_value * (1 + interest_rate) + payment
		values.append(accumulated_value)

	return values


def level_annuity_present_values(payment, number_of_periods, interest_rate):
	"""Return the present value for annuities lasting 1 through N periods.

	Payments are made at the end of each period. ``interest_rate`` is the
	rate per period expressed as a decimal.
	"""
	values = []
	present_value = 0

	for period in range(1, number_of_periods + 1):
		present_value += payment / ((1 + interest_rate) ** period)
		values.append(present_value)

	return values