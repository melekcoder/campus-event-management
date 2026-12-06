from data_store import students, events, reservations
from students import add_student, remove_student
from events import add_event, register, cancel_registration
from reports import popular_events, active_students, club_statistics


def add_sample_event(code="E1", room="A-101", time="10:00", capacity=2):
    return add_event(code, "Test", "Yazılım", "2026-01-10", time, room, capacity)


# ---------------------------------------------------------------- öğrenciler

def test_add_student():
    assert add_student("1", "Ali", "Bilgisayar", 2, ["OOP"]) is True
    assert students["1"]["name"] == "Ali"
    assert students["1"]["clubs"] == {"OOP"}


def test_duplicate_student_is_rejected():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    assert add_student("1", "Veli", "Makine", 1, []) is False
    assert students["1"]["name"] == "Ali"  # ilk kayıt değişmemeli


def test_remove_student_also_leaves_events():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()
    register("1", "E1")

    assert remove_student("1") is True
    assert "1" not in students
    assert "1" not in events["E1"]["participants"]


def test_remove_unknown_student():
    assert remove_student("999") is False


# ---------------------------------------------------------------- etkinlikler

def test_add_event_reserves_room():
    assert add_sample_event() is True
    assert ("A-101", "2026-01-10", "10:00") in reservations


def test_room_conflict_is_rejected():
    add_sample_event(code="E1")
    assert add_sample_event(code="E2") is False
    assert "E2" not in events


def test_same_room_different_time_is_allowed():
    add_sample_event(code="E1", time="10:00")
    assert add_sample_event(code="E2", time="14:00") is True


def test_duplicate_event_code_is_rejected():
    add_sample_event(code="E1", room="A-101")
    assert add_sample_event(code="E1", room="B-202") is False
    assert events["E1"]["room"] == "A-101"  # ilk etkinlik değişmemeli


def test_invalid_capacity_is_rejected():
    assert add_sample_event(capacity=0) is False
    assert add_sample_event(capacity=-5) is False
    assert events == {}


# ---------------------------------------------------------------- kayıtlar

def test_register_success():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()

    assert register("1", "E1") is True
    assert "1" in events["E1"]["participants"]
    assert "E1" in students["1"]["events"]


def test_register_unknown_student_or_event():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()

    assert register("999", "E1") is False
    assert register("1", "YOK") is False


def test_register_twice_is_rejected():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()
    register("1", "E1")

    assert register("1", "E1") is False


def test_capacity_is_enforced():
    for sid in ["1", "2", "3"]:
        add_student(sid, "Öğrenci " + sid, "Bilgisayar", 1, [])
    add_sample_event(capacity=2)

    assert register("1", "E1") is True
    assert register("2", "E1") is True
    assert register("3", "E1") is False
    assert len(events["E1"]["participants"]) == 2


def test_cancel_registration():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()
    register("1", "E1")

    assert cancel_registration("1", "E1") is True
    assert "1" not in events["E1"]["participants"]
    assert "E1" not in students["1"]["events"]


def test_cancel_without_registration():
    add_student("1", "Ali", "Bilgisayar", 2, [])
    add_sample_event()

    assert cancel_registration("1", "E1") is False


# ---------------------------------------------------------------- raporlar

def test_reports():
    for sid in ["1", "2"]:
        add_student(sid, "Öğrenci " + sid, "Bilgisayar", 1, [])
    add_event("E1", "Az", "Yazılım", "2026-01-10", "10:00", "A-101", 10)
    add_event("E2", "Çok", "Müzik", "2026-01-10", "11:00", "A-101", 10)
    register("1", "E2")
    register("2", "E2")
    register("1", "E1")

    assert [code for code, _ in popular_events()] == ["E2", "E1"]
    assert [sid for sid, _ in active_students()] == ["1", "2"]
    assert club_statistics() == {
        "Yazılım": {"event_count": 1, "participants": 1},
        "Müzik": {"event_count": 1, "participants": 2},
    }
