# from django.shortcuts import render
# from rest_framework import viewsets
# from rest_framework.decorators import action
# from rest_framework.response import Response

# from rest_framework import viewsets
# from .models import Team, Player, Match
# from .serializers import TeamSerializer, PlayerSerializer, MatchSerializer

# class TeamViewSet(viewsets.ModelViewSet):
#     queryset = Team.objects.all()
#     serializer_class = TeamSerializer

# class PlayerViewSet(viewsets.ModelViewSet):
#     queryset = Player.objects.all()
#     serializer_class = PlayerSerializer

# class MatchViewSet(viewsets.ModelViewSet):
#     queryset = Match.objects.all().order_by('-created_at')
#     serializer_class = MatchSerializer

#     @action(detail=True, methods=['post'])
#     def add_run(self, request, pk=None):
#         match = self.get_object()
#         runs = int(request.data.get("runs", 0))
#         match.add_ball(runs_scored=runs)
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def wicket(self, request, pk=None):
#         match = self.get_object()
#         match.add_ball(is_wicket=True)
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def extra(self, request, pk=None):
#         match = self.get_object()
#         extra_runs = int(request.data.get("runs", 1))
#         match._add_runs(extra_runs)
#         match.save()
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def end_over(self, request, pk=None):
#         match = self.get_object()
#         match._rotate_strike()
#         match.save()
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def change_bowler(self, request, pk=None):
#         match = self.get_object()
#         new_bowler = request.data.get("bowler_name")
#         if new_bowler:
#             match.bowler_name = new_bowler
#             match.bowler_balls = 0
#             match.bowler_overs = "0.0"
#             match.bowler_runs = 0
#             match.bowler_wickets = 0
#             match.save()
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def change_striker(self, request, pk=None):
#         match = self.get_object()
#         match._rotate_strike()
#         match.save()
#         return Response(MatchSerializer(match).data)

#     @action(detail=True, methods=['post'])
#     def start_second_innings(self, request, pk=None):
#         match = self.get_object()
#         match.striker_name = ""
#         match.non_striker_name = ""
#         match.striker_runs = 0
#         match.non_striker_runs = 0
#         match.striker_balls = 0
#         match.non_striker_balls = 0
#         match.bowler_name = ""
#         match.bowler_balls = 0
#         match.bowler_overs = "0.0"
#         match.bowler_runs = 0
#         match.bowler_wickets = 0
#         match.save()
#         return Response(MatchSerializer(match).data)














# from rest_framework import viewsets
# from rest_framework.decorators import action
# from rest_framework.response import Response

# from .models import Team, Player, Match
# from .serializers import TeamSerializer, PlayerSerializer, MatchSerializer


# class TeamViewSet(viewsets.ModelViewSet):
#     queryset = Team.objects.all()
#     serializer_class = TeamSerializer


# class PlayerViewSet(viewsets.ModelViewSet):
#     queryset = Player.objects.all()
#     serializer_class = PlayerSerializer


# class MatchViewSet(viewsets.ModelViewSet):
#     queryset = Match.objects.all().order_by("-created_at")
#     serializer_class = MatchSerializer

#     # -------------------------------
#     # ADD RUN / BALL
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def add_ball(self, request, pk=None):
#         match = self.get_object()
#         runs = int(request.data.get("runs", 0))
#         wicket = request.data.get("wicket", False)

#         if wicket:
#             match.add_ball(is_wicket=True)
#         else:
#             match.add_ball(runs_scored=runs)

#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # WICKET
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def wicket(self, request, pk=None):
#         match = self.get_object()
#         match.add_ball(is_wicket=True)
#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # EXTRAS
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def extra(self, request, pk=None):
#         match = self.get_object()
#         runs = int(request.data.get("runs", 1))

#         match._add_runs(runs)
#         match.save()

#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # CHANGE BOWLER
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def change_bowler(self, request, pk=None):
#         match = self.get_object()
#         bowler = request.data.get("bowler_name")

#         if not bowler:
#             return Response(
#                 {"error": "bowler_name is required"}, status=400
#             )

#         match.bowler_name = bowler
#         match.bowler_balls = 0
#         match.bowler_runs = 0
#         match.bowler_wickets = 0
#         match.bowler_overs = "0.0"
#         match.save()

#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # CHANGE STRIKE
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def change_striker(self, request, pk=None):
#         match = self.get_object()
#         match._rotate_strike()
#         match.save()
#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # END OVER
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def end_over(self, request, pk=None):
#         match = self.get_object()
#         match._rotate_strike()
#         match.save()
#         return Response(MatchSerializer(match).data)

#     # -------------------------------
#     # START SECOND INNINGS
#     # -------------------------------
#     @action(detail=True, methods=["post"])
#     def start_second_innings(self, request, pk=None):
#         match = self.get_object()

#         if match.current_innings == 2:
#             return Response(
#                 {"message": "Second innings already started."}
#             )

#         match.current_innings = 2

#         match.striker_name = ""
#         match.non_striker_name = ""
#         match.striker_runs = 0
#         match.non_striker_runs = 0
#         match.striker_balls = 0
#         match.non_striker_balls = 0

#         match.bowler_name = ""
#         match.bowler_balls = 0
#         match.bowler_overs = "0.0"
#         match.bowler_runs = 0
#         match.bowler_wickets = 0

#         match.save()
#         return Response(MatchSerializer(match).data)





































































from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from .models import (
    Team, Player, Match, Innings, Ball,
    BattingScorecard, BowlingScorecard
)
from .serializers import (
    TeamSerializer,
    PlayerSerializer,
    MatchSerializer,
    MatchListSerializer,
    InningsSerializer,
    BallSerializer
)

# =====================================================
# TEAM & PLAYER
# =====================================================

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer


class PlayerViewSet(viewsets.ModelViewSet):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer


# =====================================================
# MATCH LIST (HOME PAGE)
# =====================================================

class MatchList(ListAPIView):
    queryset = Match.objects.all().order_by("-created_at")
    serializer_class = MatchListSerializer


# =====================================================
# MATCH VIEWSET (LIVE SCOREBOARD)
# =====================================================

class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.all().order_by("-created_at")
    serializer_class = MatchSerializer

    # -------------------------------------------------
    # GET CURRENT INNINGS
    # -------------------------------------------------
    def get_current_innings(self, match):
        return Innings.objects.get(
            match=match,
            number=match.current_innings
        )

    # -------------------------------------------------
    # ADD BALL (RUN / DOT / WICKET / EXTRA)
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def add_ball(self, request, pk=None):
        match = self.get_object()
        innings = self.get_current_innings(match)

        runs = int(request.data.get("runs", 0))
        extra_type = request.data.get("extra_type")  # wide, noball, legbye
        is_wicket = request.data.get("is_wicket", False)

        # CURRENT OVER & BALL
        balls_in_over = Ball.objects.filter(
            innings=innings,
            over_number=int(float(innings.overs))
        ).count()

        legal_ball = extra_type is None

        # CREATE BALL
        ball = Ball.objects.create(
            match=match,
            innings=innings,
            over_number=int(float(innings.overs)),
            ball_number=balls_in_over + 1,
            runs=runs,
            is_wicket=is_wicket,
            extra_type=extra_type,
            striker=innings.striker,
            non_striker=innings.non_striker,
            bowler=innings.current_bowler,
        )

        # UPDATE SCORE
        innings.runs += runs

        if is_wicket:
            innings.wickets += 1

        # UPDATE BALL COUNT
        if legal_ball:
            balls = int((innings.overs % 1) * 10) + 1
            if balls == 6:
                innings.overs = int(innings.overs) + 1
                innings.striker, innings.non_striker = (
                    innings.non_striker,
                    innings.striker,
                )
            else:
                innings.overs = float(f"{int(innings.overs)}.{balls}")

        innings.save()

        # CHECK INNINGS END
        if innings.wickets == 10 or int(innings.overs) == match.overs_limit:
            if match.current_innings == 1:
                match.current_innings = 2
                match.save()

        return Response(
            InningsSerializer(innings).data,
            status=status.HTTP_200_OK
        )

    # -------------------------------------------------
    # DOT BALL
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def dot_ball(self, request, pk=None):
        request.data["runs"] = 0
        return self.add_ball(request, pk)

    # -------------------------------------------------
    # WICKET
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def wicket(self, request, pk=None):
        request.data["runs"] = 0
        request.data["is_wicket"] = True
        return self.add_ball(request, pk)

    # -------------------------------------------------
    # EXTRAS (WIDE / NO BALL / LEG BYE)
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def extra(self, request, pk=None):
        request.data["extra_type"] = request.data.get("extra_type")
        request.data["runs"] = int(request.data.get("runs", 1))
        return self.add_ball(request, pk)

    # -------------------------------------------------
    # CHANGE STRIKER
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def change_striker(self, request, pk=None):
        match = self.get_object()
        innings = self.get_current_innings(match)

        innings.striker, innings.non_striker = (
            innings.non_striker,
            innings.striker,
        )
        innings.save()

        return Response(InningsSerializer(innings).data)

    # -------------------------------------------------
    # CHANGE BOWLER
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def change_bowler(self, request, pk=None):
        match = self.get_object()
        innings = self.get_current_innings(match)

        bowler_id = request.data.get("bowler_id")
        if not bowler_id:
            return Response(
                {"error": "bowler_id required"},
                status=400
            )

        innings.current_bowler = Player.objects.get(id=bowler_id)
        innings.save()

        return Response(InningsSerializer(innings).data)

    # -------------------------------------------------
    # START SECOND INNINGS MANUALLY
    # -------------------------------------------------
    @action(detail=True, methods=["post"])
    def start_second_innings(self, request, pk=None):
        match = self.get_object()

        if match.current_innings == 2:
            return Response({"message": "Already in 2nd innings"})

        match.current_innings = 2
        match.save()

        return Response({"message": "Second innings started"})
