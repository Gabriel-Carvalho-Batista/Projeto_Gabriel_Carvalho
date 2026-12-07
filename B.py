class B:
    def __init__(self, B1: int = 0, B2: float = 0.0):
        self._B1 = B1
        self._B2 = B2

    def get_B1(self) -> int:
        return self._B1

    def set_B1(self, B1: int) -> None:
        self._B1 = B1

    def get_B2(self) -> float:
        return self._B2

    def set_B2(self, B2: float) -> None:
        self._B2 = B2

    def MB1(self) -> None:
        print("MB1")

    def MB2(self) -> None:
        print("MB2")

    def MB3(self) -> None:
        print("MB3")