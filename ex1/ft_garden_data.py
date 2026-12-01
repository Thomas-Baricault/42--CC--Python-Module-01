#!/usr/bin/python3

class Plant:
    """
    Representation of a plant

    Attributes
    ----------
    name : str
        The name of the plant
    height : int
        The height of the plant in cm
    days : int
        The age of the plant in days
    """

    def __init__(self, name: str, height: int, days: int) -> None:
        """
        Parameters
        ----------
        name : str
            The name of the plant
        height : int
            The height of the plant in cm
        days : int
            The age of the plant in days
        """

        self.name: str = name
        self.height: int = height
        self.days: int = days


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.height}cm, {rose.days} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.days} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.days} days old")
