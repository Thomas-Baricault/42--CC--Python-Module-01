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
    get_name_type() -> str
        Returns the plant name and type in a formatted string
    get_info() -> str
        Returns the plant informations in a formatted string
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

    def get_name_type(self) -> str:
        """Returns the plant name and type in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{self.name} (Plant)"

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{self.get_name_type()}: {self.height}cm, {self.days} days"


class Flower(Plant):
    """Representation of a flower

    Attributes
    ----------
    color : str
        The color of the flower

    Methods
    -------
    get_name_type() -> str
        Returns the flower name and type in a formatted string
    get_info() -> str
        Returns the flower informations in a formatted string
    bloom() -> None
        Make the flower bloom
    """

    def __init__(self, name: str, height: int, days: int, color: str) -> None:
        """
        Parameters
        ----------
        name : str
            The name of the flower
        height : int
            The height of the flower in cm
        days : int
            The age of the flower in days
        color : str
            The color of the flower
        """

        self.color: str = color
        super().__init__(name, height, days)

    def get_name_type(self) -> str:
        """Returns the flower name and type in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{self.name} (Flower)"

    def get_info(self) -> str:
        """Returns the flower informations in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{super().get_info()}, {self.color} color"

    def bloom(self) -> None:
        """Make the flower bloom"""

        print(f"{self.name} is blooming beautiful!")


class Tree(Plant):
    """Representation of a tree

    Attributes
    ----------
    trunk_diameter : int
        The diameter of the tree trunk in cm

    Methods
    -------
    get_name_type() -> str
        Returns the tree name and type in a formatted string
    get_info() -> str
        Returns the tree informations in a formatted string
    produce_shade() -> None
        Make the tree produce shade
    """

    def __init__(self, name: str, height: int, days: int,
                 trunk_diameter: int) -> None:
        self.trunk_diameter: int = trunk_diameter
        super().__init__(name, height, days)

    def get_name_type(self) -> str:
        """Returns the tree name and type in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{self.name} (Tree)"

    def get_info(self) -> str:
        """Returns the tree informations in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{super().get_info()}, {self.trunk_diameter}cm diameter"

    def produce_shade(self) -> None:
        """Make the tree produce shade"""

        volume = 3.14 * self.trunk_diameter * self.height / 1000
        print(f"{self.name} provides {volume:.0f} square meters of shade")


class Vegetable(Plant):
    """Representation of a vegetable

    Attributes
    ----------
    harvest_season : str
        The season in which the vegetable can be harvest
    nutritional_value : str
        The vitamin type the vegetable provide the more

    Methods
    -------
    get_name_type() -> str
        Returns the vegetable name and type in a formatted string
    get_info() -> str
        Returns the vegetable informations in a formatted string
    info() -> None
        Show in what the vegetable is rich
    """

    def __init__(self, name: str, height: int, days: int, harvest_season: str,
                 nutritional_value: str) -> None:
        self.harvest_season: str = harvest_season
        self.nutritional_value: str = nutritional_value
        super().__init__(name, height, days)

    def get_name_type(self) -> str:
        """Returns the vegetable name and type in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{self.name} (Vegetable)"

    def get_info(self) -> str:
        """Returns the vegetable informations in a formatted string

        Returns
        -------
        str
            The formatted string
        """

        return f"{super().get_info()}, {self.harvest_season} harvest"

    def info(self) -> None:
        """Show in what the vegetable is rich"""

        print(f"{self.name} is rich in {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print()
    Flower("Rose", 25, 30, "red").bloom()
    # Flower("Sunflower", 80, 45, "yellow").bloom()
    print()
    Tree("Oak", 500, 1825, 50).produce_shade()
    # Tree("Ash", 530, 795, 30).produce_shade()
    print()
    Vegetable("Tomato", 80, 90, "summer", "vitamin C").info()
    # Vegetable("Zucchini", 50, 73, "summer", "vitamin B9").info()
