import opportunity_scout as scout


def test_positive_page_scores_high():
    score, hits = scout.score_page(DEMO := scout.DEMO_PAGES[0]["text"])
    assert score >= 10 and hits


def test_doctoral_page_scores_negative():
    score, _ = scout.score_page(scout.DEMO_PAGES[1]["text"])
    assert score < 0


def test_deadline_extraction_both_formats():
    assert scout.extract_deadlines("Deadline: 15 Jan 2027.") == ["15 Jan 2027"]
    assert scout.extract_deadlines("Apply by 2027-03-01.") == ["2027-03-01"]


def test_demo_report_ranks_scholarship_first():
    report = scout.run_demo()
    assert report.index("Undergraduate Scholarship") < report.index("Doctoral Fellowship")
