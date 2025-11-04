from machine import Pin, PWM
from time import sleep


def translate(angle: float) -> int:
	"""
	Converts an angle in degrees to the corresponding input
	for the duty_u16 method of the servo class
	"""
	MIN_PULSE_US = 500.0
	MAX_PULSE_US = 2500.0
	PWM_PERIOD_US = 20000.0
	MAX_DUTY_U16 = 65535.0
	
	MIN_ANGLE = 0.0
	MAX_ANGLE = 180.0
	
	# Clamp the input angle
	if angle < MIN_ANGLE:
		clamped_angle = MIN_ANGLE
	elif angle > MAX_ANGLE:
		clamped_angle = MAX_ANGLE
	else:
		clamped_angle = angle
	
	# Calculate pulse width and scale to duty_u16
	pulse_width_us = MIN_PULSE_US + \
	                 (MAX_PULSE_US - MIN_PULSE_US) * \
	                 (clamped_angle / MAX_ANGLE)
	
	duty_u16_float = (pulse_width_us / PWM_PERIOD_US) * MAX_DUTY_U16
	
	return int(duty_u16_float)


# HARDWARE CONTROL CODE (Uses the function above)
#------------------------------------------------

SERVO_PIN = 0 
servo = PWM(Pin(SERVO_PIN))
servo.freq(50)

print("Servo control script running.")

while True:
    try:
        angle_input = input("Enter a servo angle (0 to 180 degrees) or 'q' to quit: ")

        if angle_input.lower() == 'q':
            break

        desired_angle = float(angle_input)

        # Call the translate function defined above
        duty_value = translate(desired_angle) 

        servo.duty_u16(duty_value)
        print(f"Moving to {desired_angle}° (Duty: {duty_value})")

    except ValueError:
        print("Invalid input. Please enter a number between 0 and 180.")
    except Exception as e:
        # This will catch your original NameError if you didn't define the function!
        print(f"An error occurred: {e}")

servo.deinit()
print("Servo control stopped.")