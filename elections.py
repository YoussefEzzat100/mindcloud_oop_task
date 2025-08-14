class VotingSystem:
    def __init__(self):
        self.__candidates = {}  # private dictionary to store candidates and votes

    def add_candidate(self, name):
        if name not in self.__candidates:
            self.__candidates[name] = 0
            print(f"Candidate '{name}' added.")
        else:
            print(f"Candidate '{name}' already exists.")

    def remove_candidate(self, name):
        if name in self.__candidates:
            del self.__candidates[name]
            print(f"Candidate '{name}' removed.")
        else:
            print(f"Candidate '{name}' not found.")

    def vote_to_candidate(self, name):
        if name in self.__candidates:
            self.__candidates[name] += 1
            print(f"Vote recorded for '{name}'.")
        else:
            print(f"Candidate '{name}' not found.")

    def display_winner(self):
        if not self.__candidates:
            print("No candidates in the system.")
            return
        winner = max(self.__candidates, key=self.__candidates.get)
        votes = self.__candidates[winner]
        print(f"The winner is '{winner}' with {votes} votes.")

# Example usage
vs = VotingSystem()
vs.add_candidate("Ahmed")
vs.add_candidate("Badr")
vs.vote_to_candidate("Ahmed")
vs.vote_to_candidate("Ahmed")
vs.vote_to_candidate("Badr")
vs.display_winner()