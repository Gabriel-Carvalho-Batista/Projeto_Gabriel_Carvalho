class A:
    def __init__(self, A1: int = 0, A2: float = 0.0):
        self._A1 = A1
        self._A2 = A2

    def get_A1(self) -> int:
        return self._A1

    def set_A1(self, A1: int) -> None:
        self._A1 = A1

    def get_A2(self) -> float:
        return self._A2

    def set_A2(self, A2: float) -> None:
        self._A2 = A2

    def MA1(self) -> None:
        print("MA1")

    def MA2(self) -> None:
        print("MA2")

    def MA3(self) -> None:
        print("Alteração a classe A partir do clone")

    def getSoma(self, a: int, b: int) -> int:
        return a + b
