from domain.voter import Voter

class Ballot:
    """
    An instance of a valid ballot.
    """

    def __init__(self, voter: Voter, governor_vote: str, lb2370_vote: str) -> None:
        """
        Initialize an instance of a Ballot.

        :param voter: A Voter object for which to cast a vote.
        :type voter: Voter
        :param governor_vote: The vote the voter cast for governor.
        :type governor_vote: str
        :param lb2370_vote: The vote the voter cast for LB2370.
        :type lb2370_vote: str
        """
        self.voter: Voter = voter
        self.governor_vote: str = governor_vote
        self.lb2370_vote: str = lb2370_vote