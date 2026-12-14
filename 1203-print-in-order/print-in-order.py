import threading

class Foo:
    def __init__(self):
        self.m = threading.Lock()
        self.cv = threading.Condition(self.m)
        self.turn = 0

    def first(self, printFirst: 'Callable[[], None]') -> None:
        with self.cv:
            printFirst()
            self.turn = 1
            self.cv.notify_all()

    def second(self, printSecond: 'Callable[[], None]') -> None:
        with self.cv:
            while self.turn != 1:
                self.cv.wait()
            printSecond()
            self.turn = 2
            self.cv.notify_all()

    def third(self, printThird: 'Callable[[], None]') -> None:
        with self.cv:
            while self.turn != 2:
                self.cv.wait()
            printThird()
            self.turn = 3
            self.cv.notify_all()
