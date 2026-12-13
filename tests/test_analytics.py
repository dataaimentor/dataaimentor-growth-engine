from growth_engine.analytics import analyze_posts, build_recommendations, enrich_post


def test_derived_metrics_are_calculated():
    row = enrich_post({"reach": 100, "likes": 5, "comments": 1, "saves": 3, "shares": 1, "avg_watch_seconds": 5, "video_duration_seconds": 10})
    assert row["interactions"] == 10
    assert row["engagement_rate_by_reach"] == 10.0
    assert row["watch_ratio"] == 0.5


def test_missing_metrics_remain_missing():
    result = analyze_posts([{"post_id": "x", "format": "reel"}])
    assert result["averages"]["views"] is None
    assert result["averages"]["skip_rate"] is None


def test_high_skip_rate_generates_experiment():
    analysis = analyze_posts([{"post_id": "x", "format": "reel", "skip_rate": 91, "avg_watch_seconds": 2.2, "saves": 1}])
    recommendations = build_recommendations(analysis)
    assert any("skip rate" in item["finding"].lower() for item in recommendations)


def test_medians_use_middle_pair_for_even_samples():
    result = analyze_posts([
        {"post_id": "a", "format": "reel", "views": 10, "reach": 5},
        {"post_id": "b", "format": "reel", "views": 30, "reach": 15},
    ])
    assert result["medians"]["views"] == 20
    assert result["medians"]["reach"] == 10
