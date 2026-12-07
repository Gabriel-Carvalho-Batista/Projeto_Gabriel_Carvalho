class C:
    def __init__(self, C1: str = "", C2: int = 0):
        self._C1 = C1
        self._C2 = C2

    def get_C1(self) -> str:
        return self._C1

    def set_C1(self, C1: str) -> None:
        self._C1 = C1

    def get_C2(self) -> int:
        return self._C2

    def set_C2(self, C2: int) -> None:
        self._C2 = C2

    def MC1(self) -> None:
        print("MC1")

    def MC2(self) -> None:
        print("MC2")

    def MC3(self) -> None:
        print("MC3")