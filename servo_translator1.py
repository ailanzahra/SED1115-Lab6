# Submit this file via brightspace

# You should not modify the signature (name, input, return type) of this function
def translate(angle: float) -> int:
	"""
	Converts an angle in degrees to the corresponding input
	for the duty_u16 method of the servo class
	"""
	
	# Constants derived from the lab specifications
	MIN_ANGLE = 0.0
	MAX_ANGLE = 180.0
	MIN_PULSE_US = 500.0
	MAX_PULSE_US = 2500.0
	PWM_PERIOD_US = 20000.0
	MAX_DUTY_U16 = 65535.0
	
	# Error Handeling: 
	# The servo didnt work because it only operates safely between 0 and 180 degrees (500us to 2500us).
	# Angles outside this range must be clamped to prevent dangerous extrapolation
	# and to ensure the output is within the safe duty_u16 bounds (1638 to 8192).
	if angle < MIN_ANGLE:
		clamped_angle = MIN_ANGLE
	elif angle > MAX_ANGLE:
		clamped_angle = MAX_ANGLE
	else:
		clamped_angle = angle
	
	# 1. Linear interpolation: Map the CLAMPED angle (0-180) to the pulse width (500-2500)
	# This formula is based on: start + range * ratio
	pulse_width_us = MIN_PULSE_US + \
	                 (MAX_PULSE_US - MIN_PULSE_US) * \
	                 (clamped_angle / MAX_ANGLE)
	
	# 2. Scaling: Convert pulse width (out of 20000) to duty_u16 value (out of 65535)
	duty_u16_float = (pulse_width_us / PWM_PERIOD_US) * MAX_DUTY_U16
	
	# The function must return an integer.
	return int(duty_u16_float)