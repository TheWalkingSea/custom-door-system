import RPi.GPIO as GPIO
import time

# Set the GPIO pin where your servo is connected
SERVO_PIN = 18  # Change this to your GPIO pin

# Set up GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)

# Set up PWM on the servo pin at 50Hz
pwm = GPIO.PWM(SERVO_PIN, 50)
pwm.start(0)  # Initialize with 0% duty cycle

def rotate_servo(angle):
    """
    Rotates the servo to a specified angle (0-180 degrees).
    """
    if not 0 <= angle <= 180:
        raise ValueError("Angle must be between 0 and 180")
    
    duty = 2 + (angle / 18)  # Convert angle to duty cycle
    GPIO.output(SERVO_PIN, True)
    pwm.ChangeDutyCycle(duty)
    time.sleep(0.5)  # Give the servo time to move
    GPIO.output(SERVO_PIN, False)
    pwm.ChangeDutyCycle(0)