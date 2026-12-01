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
    grow(height = 1) -> None
        Make the plant grow
    age(days = 1) -> None
        Make the plant older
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
        print(self.get_info())

    def grow(self, height: int = 1) -> None:
        """Make the plant grow

        Parameters
        ----------
        height : int, optional
            The height to grow in cm (default is 1)
        """

        self.height += height

    def age(self, days: int = 1) -> None:
        """Make the plant older

        Parameters
        ----------
        days : int, optional
            The number of days the plant gains (default is 1)
        """

        self.days += days
        delta = self.height
        self.grow(days)
        delta = self.height - delta
        print(self.get_info())
        if days == 6:
            print(f"Growth this week: +{delta}cm")
        else:
            print(f"Growth in {days} day{'s' if days > 1 else ''}: +{delta}cm")

    def get_info(self) -> str:
        """Returns the plant informations in a formated string

        Returns
        -------
        str
            the plant informations
        """

        return f"{self.name}: {self.height}cm, {self.days} days old"


if __name__ == "__main__":
    print("=== Day 1 ===")
    rose = Plant("Rose", 25, 30)
    # sunflower = Plant("Sunflower", 80, 45)
    # cactus = Plant("Cactus", 15, 120)
    print("=== Day 7 ===")
    rose.age(6)
    # sunflower.age(6)
    # cactus.age(6)
