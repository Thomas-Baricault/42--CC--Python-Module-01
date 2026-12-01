#!/usr/bin/python3

class SecurePlant:
    """Representation of a plant with secure attributes

    Methods
    -------
    get_name() -> str
        Returns the plant name
    get_height() -> int
        Returns the plant height
    get_age() -> int
        Returns the plant age
    set_height(height) -> None
        Defines the plant height
    set_age(days) -> None
        Defines the plant age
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

        self.__name: str = name
        self.__height: int = 0
        self.__days: int = 0
        print("Plant created:", self.__name)
        self.set_height(height)
        self.set_age(days)

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The plant informations
        """

        return f"{self.__name} ({self.__height}cm, {self.__days} days)"

    def get_name(self) -> str:
        """Returns the plant name

        Returns
        -------
        str
            The plant name
        """

        return self.__name

    def get_height(self) -> int:
        """Returns the plant height

        Returns
        -------
        int
            The plant height in cm
        """

        return self.__height

    def get_age(self) -> int:
        """Returns the plant age

        Returns
        -------
        int
            The plant age in days
        """

        return self.__days

    def set_height(self, height: int) -> None:
        """Defines the plant height

        The height must be gretter or equal to zero

        Parameters
        ----------
        height : int
            The height of the plant in cm
        """

        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, days: int) -> None:
        """Defines the plant age

        The age must be gretter or equal to zero

        Parameters
        ----------
        days : int
            The age of the plant in days
        """

        if days < 0:
            print(f"Invalid operation attempted: age {days} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__days = days
            print(f"Age updated: {days} days [OK]")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose", 25, 30)
    print()
    plant.set_height(-5)
    # plant.set_age(-2)
    print()
    print("Current plant:", plant.get_info())
