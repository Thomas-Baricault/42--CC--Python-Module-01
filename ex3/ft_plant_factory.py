#!/usr/bin/python3

class Plant:
    """Representation of a plant

    Attributes
    ----------
    name : str
        The name of the plant
    height : int
        The height of the plant in cm
    days : int
        The age of the plant in days

    Methods
    -------
    get_info() -> str
        Returns the plant informations in a formated string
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
        print("Created:", self.get_info())

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The plant informations
        """

        return f"{self.name} ({self.height}cm, {self.days} days)"


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    data = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120)
    ]
    plants: list[Plant] = []
    n = 0
    for infos in data:
        plants.append(Plant(*infos))
        n += 1
    print("\nTotal plants created:", n)
