"""Strength of schedule in the ranking formula."""
import pytest

from ranking import _game_score, calculate_rankings


def score(result, quality, up=0):
    return _game_score(result, "Local", "Silver", quality, up)


def test_wins_and_losses_depend_on_opponent():
    assert [score("W", q) for q in (0.0, 0.5, 1.0)] == [50, 100, 150]
    assert [score("L", q) for q in (0.0, 0.5, 1.0)] == [-35, -17.5, 0]


def test_playing_up_counts_as_at_least_an_average_opponent():
    assert score("W", 0.0, up=1) == pytest.approx(125)
    assert score("L", 0.0, up=1) == pytest.approx(-17.5)
    assert score("W", 1.0, up=1) > score("W", 0.0, up=1)


def test_same_record_harder_schedule_ranks_higher():
    """Hard and Easy are both 2-0; Hard beat the teams that win their other games."""
    results = [("Hard", "Good1"), ("Hard", "Good2"), ("Easy", "Bad1"), ("Easy", "Bad2"),
               ("Good1", "Bad1"), ("Good1", "Bad2"), ("Good2", "Bad1"), ("Good2", "Bad2")]
    games = [{"Season": "2026-27", "Home Team Name": w, "Away Team Name": l, "Home Score": 30,
              "Away Score": 20, "Event Tier": "Local", "Bracket Level": "Silver"}
             for w, l in reversed(results)]
    meta = {n: [{"Gender": "Boys", "Age Group": "6th", "Team Type": "Club"}]
            for n in ("Hard", "Easy", "Good1", "Good2", "Bad1", "Bad2")}
    ranked = [t["team_name"] for t in calculate_rankings(games, meta, "2026-27", "Boys", "6th", "Club")]
    assert ranked.index("Hard") < ranked.index("Easy")
