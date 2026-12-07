class D:
    def __init__(self, D1: str = "", D2: int = 0):
        self._D1 = D1
        self._D2 = D2

    def get_D1(self) -> str:
        return self._D1

    def set_D1(self, D1: str) -> None:
        self._D1 = D1

    def get_D2(self) -> int:
        return self._D2

    def set_D2(self, D2: int) -> None:
        self._D2 = D2

    def MD1(self) -> None:
        print("MD1")

    def MD2(self) -> None:
        print("MD2")
        
    def MD3(self) -> None:
        print("MD3")
        
    def MD4(self) -> None:
        print("MD4")
