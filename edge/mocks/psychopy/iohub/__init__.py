# Mock iohub
def launchHubServer(**kwargs):
    return MockHub()

class MockHub:
    def quit(self):
        pass
