# Question 1 - Player Management (completed practice version)
#
# Create a Player class with private attributes playerId (int), playerName
# (str), runs (int), playerType (str) and matchType (str). Provide a
# parameterized constructor, getters and setters.
#
# In Solution, implement findPlayerByMatchType for a list of players and a
# match type. Match case-insensitively and return the matching Player objects
# sorted by playerId in descending order.
#
# Reconstructed requirements for practice
# Implement both methods as static methods. findPlayerByMatchType(players,
# matchType) returns an empty list when no player matches.
#
# findPlayerWithLowestRuns(players, playerType) returns the Player with
# the fewest runs among those matching the player type, ignoring case.
# Return the first in input order for ties and None if there is no match.
# The two searches are independent.
#
# Input (one value per line)
# Read four players, each in the attribute order above.
# Then read the match type followed by the player type.
#
# Output
# Print each matching player ID on its own line in descending order,
# or "No player found for the given match type".
# Then print the name of the player with the fewest runs for the requested
# player type, or "No player found for the given player type".
#
# Sample input
# 101
# Asha Rao
# 75
# Batter
# ODI
# 104
# Ravi Shah
# 12
# Bowler
# Test
# 103
# Neha Das
# 31
# Bowler
# ODI
# 102
# Kabir Sen
# 40
# Batter
# T20
# odi
# bowler
#
# Sample output
# 103
# 101
# Ravi Shah

class Player:
    def __init__(self, playerId, playerName, runs, playerType, matchType):
        self.__playerId = playerId
        self.__playerName = playerName
        self.__runs = runs
        self.__playerType = playerType
        self.__matchType = matchType

    def get_playerId(self):
        return self.__playerId

    def set_playerId(self, playerId):
        self.__playerId = playerId

    def get_name(self):
        return self.__playerName

    def set_name(self, name):
        self.__playerName = name

    def get_runs(self):
        return self.__runs

    def set_runs(self, runs):
        self.__runs = runs

    def get_playerType(self):
        return self.__playerType

    def set_playerType(self, playerType):
        self.__playerType = playerType

    def get_matchType(self):
        return self.__matchType

    def set_matchType(self, matchType):
        self.__matchType = matchType


class Solution:
    @staticmethod
    def findPlayerByMatchType(players, matchType):
        matched = []

        for player in players:
            if player.get_matchType().lower() == matchType.lower():
                matched.append(player)

        matched.sort(key=lambda player: player.get_playerId(), reverse=True)
        return matched

    @staticmethod
    def findPlayerWithLowestRuns(players, playerType):
        lowest = None

        for player in players:
            if player.get_playerType().lower() == playerType.lower():
                if lowest is None or player.get_runs() < lowest.get_runs():
                    lowest = player

        return lowest


if __name__ == "__main__":
    players = []

    for i in range(4):
        playerId = int(input())
        playerName = input().strip()
        runs = int(input())
        playerType = input().strip()
        matchType = input().strip()

        player = Player(playerId, playerName, runs, playerType, matchType)
        players.append(player)

    search_match = input().strip()
    search_type = input().strip()

    matched = Solution.findPlayerByMatchType(players, search_match)
    if matched:
        for player in matched:
            print(player.get_playerId())
    else:
        print("No player found for the given match type")

    lowest = Solution.findPlayerWithLowestRuns(players, search_type)
    if lowest is None:
        print("No player found for the given player type")
    else:
        print(lowest.get_name())
