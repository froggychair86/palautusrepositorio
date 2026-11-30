class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def gain_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        score = ""
        score_names = ["Love", "Fifteen", "Thirty", "Forty"]

        if self.player1_score == self.player2_score:
            if self.player1_score <= 2:
                score = score_names[self.player1_score] + "-" + "All"
            else:
                score = "Deuce"

        elif self.player1_score >= 4 or self.player2_score >= 4:

            if self.player1_score - self.player2_score == 1:
                score = "Advantage player1"
            elif self.player2_score - self.player1_score == 1:
                score = "Advantage player2"
            elif self.player1_score - self.player2_score >= 2:
                score = "Win for player1"
            elif self.player2_score - self.player1_score >= 2:
                score = "Win for player2"

        else:
            score = score_names[self.player1_score] + "-" + score_names[self.player2_score]

        return score
