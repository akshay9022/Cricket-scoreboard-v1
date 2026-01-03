# from django.db import models

# class Team(models.Model):
#     name = models.CharField(max_length=100)

#     def __str__(self):
#         return self.name

# class Player(models.Model):
#     name = models.CharField(max_length=100)
#     team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')

#     def __str__(self):
#         return f"{self.name} ({self.team.name})"

# class Match(models.Model):
#     STATUS_CHOICES = [
#         ('UPCOMING', 'UPCOMING'),
#         ('LIVE', 'LIVE'),
#         ('FINISHED', 'FINISHED'),
#     ]

#     team_a = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_as_team_a')
#     team_b = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_as_team_b')

#     overs_limit = models.IntegerField(default=20)

#     # Track innings: 1 = Team A batting, 2 = Team B batting
#     current_innings = models.IntegerField(default=1)

#     # Team scores
#     runs_team_a = models.IntegerField(default=0)
#     wickets_team_a = models.IntegerField(default=0)
#     overs_team_a = models.FloatField(default=0.0)

#     runs_team_b = models.IntegerField(default=0)
#     wickets_team_b = models.IntegerField(default=0)
#     overs_team_b = models.FloatField(default=0.0)

#     # Batsmen
#     striker_name = models.CharField(max_length=200, blank=True, default="")
#     striker_runs = models.IntegerField(default=0)
#     striker_balls = models.IntegerField(default=0)

#     non_striker_name = models.CharField(max_length=200, blank=True, default="")
#     non_striker_runs = models.IntegerField(default=0)
#     non_striker_balls = models.IntegerField(default=0)

#     # Bowler
#     bowler_name = models.CharField(max_length=200, blank=True, default="")
#     bowler_balls = models.IntegerField(default=0)
#     bowler_overs = models.CharField(max_length=10, blank=True, default="0.0")
#     bowler_runs = models.IntegerField(default=0)
#     bowler_wickets = models.IntegerField(default=0)

#     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='UPCOMING')
#     created_at = models.DateTimeField(auto_now_add=True)

#     # -------------------------------------------------------------------
#     # BUSINESS LOGIC
#     # -------------------------------------------------------------------

#     def add_ball(self, runs_scored=0, is_wicket=False):
#         self.striker_balls += 1
#         self.bowler_balls += 1

#         if is_wicket:
#             self._handle_wicket()
#         else:
#             self._add_runs(runs_scored)

#         self._update_bowler_overs()
#         self._update_team_overs()
#         self._check_innings_end()

#         self.save()

#     # -------------------------------------------------------------------
#     # RUNS
#     # -------------------------------------------------------------------
#     def _add_runs(self, runs):
#         self.striker_runs += runs

#         if self.current_innings == 1:
#             self.runs_team_a += runs
#         else:
#             self.runs_team_b += runs

#         self.bowler_runs += runs

#         if runs % 2 != 0:
#             self._rotate_strike()

#     # -------------------------------------------------------------------
#     # WICKET
#     # -------------------------------------------------------------------
#     def _handle_wicket(self):
#         if self.current_innings == 1:
#             self.wickets_team_a += 1
#         else:
#             self.wickets_team_b += 1

#         self.striker_name = "--- NEW BATSMAN REQUIRED ---"
#         self.striker_runs = 0
#         self.striker_balls = 0

#         self.bowler_wickets += 1

#     # -------------------------------------------------------------------
#     # STRIKE ROTATION
#     # -------------------------------------------------------------------
#     def _rotate_strike(self):
#         self.striker_name, self.non_striker_name = self.non_striker_name, self.striker_name
#         self.striker_runs, self.non_striker_runs = self.non_striker_runs, self.striker_runs
#         self.striker_balls, self.non_striker_balls = self.non_striker_balls, self.striker_balls

#     # -------------------------------------------------------------------
#     # OVERS
#     # -------------------------------------------------------------------
#     def _update_bowler_overs(self):
#         overs = self.bowler_balls // 6
#         balls = self.bowler_balls % 6
#         self.bowler_overs = f"{overs}.{balls}"

#     def _update_team_overs(self):
#         if self.current_innings == 1:
#             total_balls = int(self.overs_team_a * 6) + 1
#             self.overs_team_a = round(total_balls // 6 + (total_balls % 6) / 10, 1)
#         else:
#             total_balls = int(self.overs_team_b * 6) + 1
#             self.overs_team_b = round(total_balls // 6 + (total_balls % 6) / 10, 1)

#     # -------------------------------------------------------------------
#     # CHECK INNINGS END
#     # -------------------------------------------------------------------
#     def _check_innings_end(self):
#         # FIRST INNINGS → TEAM A BATTING
#         if self.current_innings == 1:
#             if self.overs_team_a >= self.overs_limit or self.wickets_team_a >= 10:
#                 self.current_innings = 2  # Switch innings
#                 # Reset batsmen + bowler automatically
#                 self.striker_name = ""
#                 self.non_striker_name = ""
#                 self.striker_runs = self.striker_balls = 0
#                 self.non_striker_runs = self.non_striker_balls = 0
#                 self.bowler_name = ""
#                 self.bowler_balls = 0
#                 self.bowler_overs = "0.0"
#                 self.bowler_runs = 0
#                 self.bowler_wickets = 0

#         # SECOND INNINGS → TEAM B BATTING
#         else:
#             if self.runs_team_b > self.runs_team_a:
#                 self.status = "FINISHED"
#             if self.overs_team_b >= self.overs_limit or self.wickets_team_b >= 10:
#                 self.status = "FINISHED"

#     # -------------------------------------------------------------------
#     # HELPER
#     # -------------------------------------------------------------------
#     def is_second_innings(self):
#         return self.current_innings == 2

#     def __str__(self):
#         return f"{self.team_a} vs {self.team_b}"
#     def __str__(self):
#         return f"{self.team_a} vs {self.team_b}"


























from django.db import models


# -------------------------
# Team & Player
# -------------------------

class Team(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Player(models.Model):
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="players")

    def __str__(self):
        return self.name


# -------------------------
# Match
# -------------------------

class Match(models.Model):
    STATUS_CHOICES = [
        ("UPCOMING", "UPCOMING"),
        ("LIVE", "LIVE"),
        ("FINISHED", "FINISHED"),
    ]

    MATCH_TYPES = [
        ("T20", "T20"),
        ("ODI", "ODI"),
        ("TEST", "TEST"),
        ("T10", "T10"),
    ]

    team_a = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="team_a_matches")
    team_b = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="team_b_matches")

    overs_limit = models.IntegerField(default=20)
    match_type = models.CharField(max_length=10, choices=MATCH_TYPES, default="T20")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="UPCOMING")
    current_innings = models.IntegerField(default=1)

    toss_winner = models.ForeignKey(Team, null=True, blank=True,
                                    on_delete=models.SET_NULL, related_name="toss_won")
    toss_decision = models.CharField(max_length=10, choices=[("BAT", "BAT"), ("BOWL", "BOWL")],
                                     null=True, blank=True)
    venue = models.CharField(max_length=200, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    # Running totals
    runs_team_a = models.IntegerField(default=0)
    wickets_team_a = models.IntegerField(default=0)
    overs_team_a = models.CharField(max_length=10, default="0.0")

    runs_team_b = models.IntegerField(default=0)
    wickets_team_b = models.IntegerField(default=0)
    overs_team_b = models.CharField(max_length=10, default="0.0")

    batting_team = models.ForeignKey(Team, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="batting_matches")
    bowling_team = models.ForeignKey(Team, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="bowling_matches")

    striker = models.ForeignKey(Player, null=True, blank=True,
                                on_delete=models.SET_NULL, related_name="striker_matches")
    non_striker = models.ForeignKey(Player, null=True, blank=True,
                                    on_delete=models.SET_NULL, related_name="non_striker_matches")
    current_bowler = models.ForeignKey(Player, null=True, blank=True,
                                       on_delete=models.SET_NULL, related_name="bowler_matches")

    def __str__(self):
        return f"{self.team_a} vs {self.team_b}"


# -------------------------
# Ball-by-ball model
# -------------------------

class Ball(models.Model):
    EXTRA_CHOICES = [
        ("WIDE", "WIDE"),
        ("NO_BALL", "NO_BALL"),
        ("LEGBYE", "LEGBYE"),
        ("BYE", "BYE"),
    ]

    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="balls")
    innings = models.IntegerField(default=1)

    over_number = models.IntegerField(default=0)
    ball_number = models.IntegerField(default=1)  # 1-6

    runs = models.IntegerField(default=0)
    is_wicket = models.BooleanField(default=False)
    extra_type = models.CharField(max_length=10, choices=EXTRA_CHOICES, null=True, blank=True)

    striker = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL,
                                related_name="striker_balls")
    non_striker = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL,
                                    related_name="non_striker_balls")
    bowler = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL,
                               related_name="bowler_balls")

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Innings {self.innings} - Over {self.over_number}.{self.ball_number} - Runs: {self.runs}"


# -------------------------
# Batting Scorecard
# -------------------------

class BattingScorecard(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="batting_scorecard", null=True, blank=True)
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="batting_records")
    runs = models.IntegerField(default=0)
    balls = models.IntegerField(default=0)
    fours = models.IntegerField(default=0)
    sixes = models.IntegerField(default=0)
    dismissal = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.player.name} - {self.runs} ({self.balls})"


# -------------------------
# Bowling Scorecard
# -------------------------

class BowlingScorecard(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="bowling_scorecard", null=True, blank=True)
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="bowling_records")
    overs = models.CharField(max_length=10, default="0.0")
    maiden_overs = models.IntegerField(default=0)
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.player.name} - {self.overs} overs, {self.wickets} wickets"
class Innings(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="innings")
    number = models.IntegerField(default=1)  # 1 or 2

    batting_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="innings_batting")
    bowling_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="innings_bowling")

    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    overs = models.CharField(max_length=10, default="0.0")

    striker = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL, related_name="innings_striker")
    non_striker = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL, related_name="innings_non_striker")
    current_bowler = models.ForeignKey(Player, null=True, blank=True, on_delete=models.SET_NULL, related_name="innings_bowler")

    def __str__(self):
        return f"Innings {self.number} - {self.match}"
