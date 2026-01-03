# from rest_framework import serializers
# from .models import Team, Player, Match

# class TeamSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Team
#         fields = '__all__'


# class PlayerSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Player
#         fields = '__all__'


# class MatchSerializer(serializers.ModelSerializer):
#     team_a_name = serializers.CharField(source='team_a.name', read_only=True)
#     team_b_name = serializers.CharField(source='team_b.name', read_only=True)

#     batting_team = serializers.SerializerMethodField()
#     bowling_team = serializers.SerializerMethodField()

#     class Meta:
#         model = Match
#         fields = [
#             'id',
#             'team_a', 'team_b',
#             'team_a_name', 'team_b_name',
#             'overs_limit',

#             'runs_team_a', 'wickets_team_a', 'overs_team_a',
#             'runs_team_b', 'wickets_team_b', 'overs_team_b',

#             'striker_name', 'striker_runs', 'striker_balls',
#             'non_striker_name', 'non_striker_runs', 'non_striker_balls',

#             'bowler_name', 'bowler_balls', 'bowler_overs',
#             'bowler_runs', 'bowler_wickets',

#             'status', 'created_at',

#             'batting_team', 'bowling_team',
#         ]

#     def get_batting_team(self, obj):
#         if not obj.is_second_innings():
#             return obj.team_a.name
#         return obj.team_b.name

#     def get_bowling_team(self, obj):
#         if not obj.is_second_innings():
#             return obj.team_b.name
#         return obj.team_a.name














































from rest_framework import serializers
from .models import (
    Team, Player, Match, Innings, Ball,
    BattingScorecard, BowlingScorecard
)

# =========================================================
# TEAM & PLAYER
# =========================================================

class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = "__all__"


class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Player
        fields = "__all__"


# =========================================================
# BATTING & BOWLING SCORECARDS
# =========================================================

class BattingScorecardSerializer(serializers.ModelSerializer):
    player_name = serializers.CharField(source="player.name", read_only=True)

    class Meta:
        model = BattingScorecard
        fields = [
            "id",
            "player", "player_name",
            "runs", "balls", "fours", "sixes",
            "dismissal",
        ]


class BowlingScorecardSerializer(serializers.ModelSerializer):
    player_name = serializers.CharField(source="player.name", read_only=True)

    class Meta:
        model = BowlingScorecard
        fields = [
            "id",
            "player", "player_name",
            "overs", "maiden_overs",
            "runs", "wickets",
        ]


# =========================================================
# BALL BY BALL
# =========================================================

class BallSerializer(serializers.ModelSerializer):
    striker_name = serializers.CharField(source="striker.name", read_only=True)
    non_striker_name = serializers.CharField(source="non_striker.name", read_only=True)
    bowler_name = serializers.CharField(source="bowler.name", read_only=True)

    class Meta:
        model = Ball
        fields = [
            "id",
            "innings",
            "over_number",
            "ball_number",
            "runs",
            "is_wicket",
            "extra_type",
            "striker", "striker_name",
            "non_striker", "non_striker_name",
            "bowler", "bowler_name",
            "timestamp",
        ]


# =========================================================
# INNINGS (LIVE SCORE)
# =========================================================

class InningsSerializer(serializers.ModelSerializer):
    batting_team_name = serializers.CharField(source="batting_team.name", read_only=True)
    bowling_team_name = serializers.CharField(source="bowling_team.name", read_only=True)

    striker_name = serializers.CharField(source="striker.name", read_only=True)
    non_striker_name = serializers.CharField(source="non_striker.name", read_only=True)
    current_bowler_name = serializers.CharField(source="current_bowler.name", read_only=True)

    batting_scorecard = BattingScorecardSerializer(many=True, read_only=True)
    bowling_scorecard = BowlingScorecardSerializer(many=True, read_only=True)

    class Meta:
        model = Innings
        fields = [
            "id",
            "number",

            "batting_team", "batting_team_name",
            "bowling_team", "bowling_team_name",

            "runs",
            "wickets",
            "overs",

            "striker", "striker_name",
            "non_striker", "non_striker_name",
            "current_bowler", "current_bowler_name",

            "batting_scorecard",
            "bowling_scorecard",
        ]


# =========================================================
# MATCH DETAIL (FULL LIVE VIEW)
# =========================================================

class MatchSerializer(serializers.ModelSerializer):
    team_a_name = serializers.CharField(source="team_a.name", read_only=True)
    team_b_name = serializers.CharField(source="team_b.name", read_only=True)
    toss_winner_name = serializers.CharField(source="toss_winner.name", read_only=True)

    innings = InningsSerializer(many=True, read_only=True)

    class Meta:
        model = Match
        fields = [
            "id",
            "team_a", "team_b",
            "team_a_name", "team_b_name",

            "match_type",
            "overs_limit",
            "status",
            "current_innings",

            "toss_winner", "toss_winner_name",
            "toss_decision",
            "venue",

            "innings",
            "created_at",
        ]


# =========================================================
# MATCH LIST (FRONTEND HOME PAGE)
# =========================================================

class MatchListSerializer(serializers.ModelSerializer):
    team_a_name = serializers.CharField(source="team_a.name", read_only=True)
    team_b_name = serializers.CharField(source="team_b.name", read_only=True)

    class Meta:
        model = Match
        fields = [
            "id",
            "team_a_name",
            "team_b_name",
            "match_type",
            "status",
            "overs_limit",
            "created_at",
        ]
