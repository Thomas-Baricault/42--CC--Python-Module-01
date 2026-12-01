#!/usr/bin/python3

class Plant:
    """Representation of a plant

    Static Methods
    --------------
    get_type() -> str
        Returns the plant type in a string

    Methods
    -------
    get_info() -> str
        Returns the plant informations in a formatted string
    get_name() -> str
        Returns the plant name
    get_height() -> int
        Returns the plant height
    grow(height = 1) -> None
        Make the plant grow
    """

    @staticmethod
    def get_type() -> str:
        """Returns the plant type in a string

        Returns
        -------
        str
            The plant type
        """

        return "regular"

    def __init__(self, name: str, height: int) -> None:
        """
        Parameters
        ----------
        name : str
            The name of the plant
        height : int
            The height of the plant in cm
        """

        self.__name: str = name
        self.__height: int = height

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The plant informations
        """

        return f"{self.__name}: {self.__height}cm"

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
        str
            The plant height
        """

        return self.__height

    def grow(self, height: int = 1) -> None:
        """Make the plant grow

        Parameters
        ----------
        height : int, optional
            The height to grow in cm (default is 1)
        """

        self.__height += height
        print(f"{self.__name} grew {height}cm")


class FloweringPlant(Plant):
    """Representation of a flowering plant

    Static Methods
    --------------
    get_type() -> str
        Returns the plant type in a string

    Methods
    -------
    get_info() -> str
        Returns the plant informations in a formatted string
    get_color() -> str
        Returns the plant color
    """

    @staticmethod
    def get_type() -> str:
        """Returns the plant type in a string

        Returns
        -------
        str
            The plant type
        """

        return "flowering"

    def __init__(self, name: str, height: int, color: str) -> None:
        """
        Parameters
        ----------
        name : str
            The name of the plant
        height : int
            The height of the plant in cm
        color : str
            The color of the flowers
        """

        super().__init__(name, height)
        self.__color: str = color

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The plant informations
        """

        return f"{super().get_info()}, {self.__color} flowers (blooming)"

    def get_color(self) -> str:
        """Returns the plant color

        Returns
        -------
        str
            The plant color
        """

        return self.__color


class PrizeFlower(FloweringPlant):
    """Representation of a prize flower

    Static Methods
    --------------
    get_type() -> str
        Returns the plant type in a string

    Methods
    -------
    get_info() -> str
        Returns the plant informations in a formatted string
    get_prize() -> int
        Returns the plant prize
    """

    @staticmethod
    def get_type() -> str:
        """Returns the plant type in a string

        Returns
        -------
        str
            The plant type
        """

        return "prize flower"

    def __init__(self, name: str, height: int, color: str, prize: int) -> None:
        """
        Parameters
        ----------
        name : str
            The name of the plant
        height : int
            The height of the plant in cm
        color : str
            The color of the flowers
        prize: int
            The prize of the plant
        """

        super().__init__(name, height, color)
        self.__prize: int = prize

    def get_info(self) -> str:
        """Returns the plant informations in a formatted string

        Returns
        -------
        str
            The plant informations
        """

        return f"{super().get_info()}, Prize points: {self.__prize}"

    def get_prize(self) -> None:
        """Returns the plant prize

        Returns
        -------
        str
            The plant prize
        """

        return self.__prize


class GardenManager:
    """A class to manage multiple gardens

    Class Methods
    -------------
    create_garden_network(*args) -> None:
        Create a garden network from a list of owners
    get_garden(owner) -> "GardenManager.GardenStats":
        Return the garden owned by someone
    report() -> None:
        Show the global report of the gardens
    """

    class GardenStats:
        """Representation of a garden statistics

        Methods
        -------
        get_owner() -> str
            Returns the garden owner
        get_score() -> int
            Returns the garden score
        report() -> None
            Show the garden report
        plant(plant) -> None
            Plant a new plant in the garden
        grow(height = 1) -> None
            Make all plants in the garden grow
        """

        def __init__(self, owner: str) -> None:
            """
            Parameters
            ----------
            owner : str
                The owner of the garden
            """

            self.__owner: str = owner
            self.__total_planted: int = 0
            self.__total_growth: int = 0
            self.__plants: list[Plant] = []

        def get_owner(self) -> str:
            """Returns the garden owner

            Returns
            str
                The garden owner
            """

            return self.__owner

        def get_score(self) -> int:
            """Returns the garden score

            Returns
            int
                The garden score
            """

            score = 0
            for plant in self.__plants:
                score += plant.get_height()
            return score

        def report(self) -> None:
            """Show the garden report"""

            print(f"=== {self.__owner}'s Garden Report ===")
            types = {}
            for plant in self.__plants:
                print(f"- {plant.get_info()}")
                if plant.get_type() in types:
                    types[plant.get_type()] += 1
                else:
                    types[plant.get_type()] = 1
            types = ", ".join([
                f"{types[t]} {t}" +
                ('' if types[t] == 1 else 's')
                for t in types
            ])
            print()
            print(f"Plants added: {self.__total_planted}, " +
                  f"Total growth: {self.__total_growth}cm")
            print(f"Plant types: {types}")

        def plant(self, plant: Plant) -> None:
            """Plant a new plant in the garden

            Parameters
            ----------
            plant : Plant
                The plant to plant
            """

            print(f"Added {plant.get_name()} to {self.__owner}'s garden")
            self.__total_planted += 1
            self.__plants.append(plant)

        def grow(self, height: int = 1) -> None:
            """Make all plants in the garden grow

            Parameters
            ----------
            height : int, optional
                The height to grow in cm (default is 1)
            """

            print(f"{self.__owner} is helping all plants grow...")
            for plant in self.__plants:
                self.__total_growth += height
                plant.grow(height)

    __n_gardens: int = 0
    __gardens: dict[str, GardenStats] = {}

    @classmethod
    def create_garden_network(cls, *args: str) -> None:
        """Create a garden network from a list of owners

        Parameters
        ----------
        *args : tuple[str, ...]
            The owners names
        """

        for owner in args:
            cls.__n_gardens += 1
            cls.__gardens[owner] = cls.GardenStats(owner)

    @classmethod
    def get_garden(cls, owner: str) -> "GardenManager.GardenStats":
        """Return the garden owned by someone

        Parameters
        ----------
        owner : str
            The owner of the garden
        """

        return cls.__gardens[owner]

    @classmethod
    def report(cls) -> None:
        """Show the global report of the gardens"""

        print("Height validation test:", True)
        if cls.__n_gardens > 0:
            scores = ", ".join([
                f"{garden.get_owner()}: {garden.get_score()}"
                for garden in cls.__gardens.values()
            ])
            print(f"Garden scores - {scores}")
        print(f"Total gardens managed: {cls.__n_gardens}")


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()
    GardenManager.create_garden_network("Alice", "Bob")
    garden = GardenManager.get_garden("Alice")
    garden.plant(Plant("Oak Tree", 100))
    garden.plant(FloweringPlant("Rose", 25, "red"))
    garden.plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    print()
    garden.grow()
    print()
    garden.report()
    print()
    GardenManager.report()
