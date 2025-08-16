class CountDown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        self.current = self.start
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        else:
            val = self.current
            self.current -= 1
            return val

# Example usage
if __name__ == "__main__":
    countdown = CountDown(5)
    for number in countdown:
        print(number)