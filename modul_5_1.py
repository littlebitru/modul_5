class StringVar:
    def __init__(self, value=""):
        self._value = str(value)

    def set(self, value):
        self._value = str(value)  

    def get(self):
        return self._value



s = StringVar("hello")
print(s.get())
s.set("world")
print(s.get())
