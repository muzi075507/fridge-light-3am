from main import best_line, candidates

def test_line_fits_and_names_everything():
    line = best_line()
    assert len(line) <= 160
    assert "3" in line and "a.m." in line
    assert any(w in line for w in ["tiramisu", "dumplings", "cheese", "pad thai", "cake"])
    assert "breakfast" in line or "tomorrow" in line

def test_candidates_all_fit():
    assert all(len(c) <= 160 for c in candidates())
