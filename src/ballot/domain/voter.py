class Voter:
    """
    An instance of a valid Voter.
    """

    def __init__(self, first: str, last: str, id: int) -> None:
        """
        Initialize a Voter object.

        :param first: The voter's first name.
        :type first: str
        :param last: The voter's last name.
        :type last: str
        :param id: The voter's ID.
        :type id: int
        """
        self.first: str = first
        self.last: str = last
        self.id: int = id