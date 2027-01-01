import main as course_main


def test_mark_lesson_complete_updates_exact_index_for_duplicate_titles():
    plan = {
        "lessons": [
            {"title": "Intro", "status": "complete", "youtube_id": "YT_first"},
            {"title": "  intro  ", "status": "pending", "youtube_id": None},
        ]
    }

    course_main.mark_lesson_complete(plan, 1, "YT_second")

    assert plan["lessons"][0] == {
        "title": "Intro",
        "status": "complete",
        "youtube_id": "YT_first",
    }
    assert plan["lessons"][1] == {
        "title": "  intro  ",
        "status": "complete",
        "youtube_id": "YT_second",
    }
