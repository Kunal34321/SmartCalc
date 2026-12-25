
class CalculatorMemory:

    def __init__(self):

        self.value = 0
        self.initialized = False

    def clear(self):

        self.value = 0
        self.initialized = False

    def store(self, number):

        self.value = number
        self.initialized = True

    def recall(self):

        if not self.initialized:
            return None

        return self.value

    def add(self, number):

        self.value += number
        self.initialized = True

    def subtract(self, number):

        self.value -= number
        self.initialized = True
