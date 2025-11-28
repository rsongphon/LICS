# Mock PsychoPy for headless testing
import logging

logger = logging.getLogger("MockPsychoPy")

class MockObject:
    def __init__(self, *args, **kwargs):
        pass
    def __call__(self, *args, **kwargs):
        return MockObject()
    def __getattr__(self, name):
        return MockObject()
    def __setattr__(self, name, value):
        pass

# Mock modules
locale_setup = MockObject()
prefs = MockObject()
sound = MockObject()
gui = MockObject()
visual = MockObject()
core = MockObject()
data = MockObject()
logging = MockObject()
clock = MockObject()
colors = MockObject()
layout = MockObject()
hardware = MockObject()

# Specific mocks to prevent crashes
class Window(MockObject):
    def __init__(self, *args, **kwargs):
        logger.info("Mock Window created")
    def flip(self):
        pass
    def close(self):
        pass

visual.Window = Window
visual.TextStim = MockObject
visual.ImageStim = MockObject

class Clock:
    def getTime(self):
        return 0.0
    def reset(self):
        pass

core.Clock = Clock
core.wait = lambda x: None
def mock_quit():
    raise SystemExit(0)
core.quit = mock_quit

class MockKeyboard:
    def __init__(self, *args, **kwargs):
        self.calls = 0
    def getKeys(self, *args, **kwargs):
        self.calls += 1
        if self.calls > 10: # Exit after 10 checks
            return ['escape']
        return []

# Mouse mock for touch task testing
class MockMouse:
    def __init__(self, *args, **kwargs):
        self._click_count = 0
        self._pos = [0.0, 0.0]

    def clickReset(self):
        self._click_count = 0

    def getPressed(self, getTime=False):
        self._click_count += 1
        # Simulate a touch after a few checks for testing
        # This allows the touch task to progress through trials
        if 5 <= self._click_count <= 7:
            if getTime:
                return ([1, 0, 0], [0.5, 0, 0])
            return [1, 0, 0]
        if getTime:
            return ([0, 0, 0], [0, 0, 0])
        return [0, 0, 0]

    def getPos(self):
        # Return position near center (likely to hit target)
        return self._pos


# Create a proper event module
class EventModule:
    @staticmethod
    def getKeys(**kwargs):
        return []

    @staticmethod
    def waitKeys(**kwargs):
        return []

    Keyboard = MockKeyboard
    Mouse = MockMouse


event = EventModule()

# Sound mock for touch task testing
class MockSound:
    def __init__(self, *args, **kwargs):
        pass

    def play(self):
        logger.info("Mock sound played")

    def stop(self):
        pass


sound.Sound = MockSound

# Visual Rect mock for touch target
class MockRect:
    def __init__(self, *args, **kwargs):
        self.pos = kwargs.get('pos', [0, 0])
        self.width = kwargs.get('width', 0.5)
        self.height = kwargs.get('height', 0.5)
        self.fillColor = kwargs.get('fillColor', 'white')
        self.lineColor = kwargs.get('lineColor', None)

    def draw(self):
        pass


visual.Rect = MockRect

logging.console = MockObject()
logging.LogFile = MockObject()
