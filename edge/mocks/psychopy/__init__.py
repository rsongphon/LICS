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

# Create a proper event module
class EventModule:
    @staticmethod
    def getKeys(**kwargs):
        return []
    
    @staticmethod
    def waitKeys(**kwargs):
        return []
    
    Keyboard = MockKeyboard

event = EventModule()

logging.console = MockObject()
logging.LogFile = MockObject()
