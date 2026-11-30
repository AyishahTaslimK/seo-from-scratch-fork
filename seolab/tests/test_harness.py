from seolab import unwrap


def test_a_phrase_can_cross_a_line():
    assert unwrap("Tap Show\nmore, then\n  wait.\n\nNew one") == "Tap Show more, then wait.\n\nNew one"


def test_lists_join_their_own_lines_only():
    assert unwrap("Intro:\n- one\n  more\n- two\n1. three") == "Intro:\n- one more\n- two\n1. three"


def test_tables_headings_and_code_do_not_change():
    text = "| a | b |\n|---|---|\n| 1 | 2 |\n### Title\nprose\n```text\n/\n  /plants\n```\nafter"
    assert unwrap(text) == text
