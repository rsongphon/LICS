import logging

logger = logging.getLogger("MockGPIO")

BCM = "BCM"
OUT = "OUT"
IN = "IN"
HIGH = 1
LOW = 0

def setmode(mode):
    logger.info(f"Set mode to {mode}")

def setup(pin, mode):
    logger.info(f"Setup pin {pin} to {mode}")

def output(pin, state):
    logger.info(f"Output pin {pin} to {state}")

def input(pin):
    logger.info(f"Input pin {pin}")
    return 0

def cleanup():
    logger.info("Cleanup")
