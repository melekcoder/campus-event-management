# events.py
from data_store import events, students, reservations


def add_event(code, name, club, date, time, room, capacity):
    """Yeni etkinlik oluşturur. Başarılıysa True, değilse False döndürür."""
    if code in events:
        print("Bu kodla bir etkinlik zaten var.")
        return False

    if not isinstance(capacity, int) or capacity <= 0:
        print("Kapasite pozitif bir tam sayı olmalı.")
        return False

    reservation_key = (room, date, time)
    if reservation_key in reservations:
        print("Bu oda, tarih ve saatte başka bir etkinlik var.")
        return False

    events[code] = {
        "name": name,
        "club": club,
        "date": (date, time),
        "room": room,
        "capacity": capacity,
        "participants": set()
    }

    reservations.add(reservation_key)
    print(f"{code} kodlu etkinlik oluşturuldu.")
    return True


def register(student_id, event_code):
    """Öğrenciyi etkinliğe kaydeder. Başarılıysa True, değilse False döndürür."""
    if student_id not in students:
        print("Öğrenci bulunamadı.")
        return False

    if event_code not in events:
        print("Etkinlik bulunamadı.")
        return False

    event = events[event_code]
    student = students[student_id]

    # Önce bu kontrol: kayıtlı öğrenciye "kapasite dolu" demek yanıltıcı olur
    if student_id in event["participants"]:
        print("Öğrenci zaten kayıtlı.")
        return False

    if len(event["participants"]) >= event["capacity"]:
        print("Etkinlik kapasitesi dolu.")
        return False

    event["participants"].add(student_id)
    student["events"].add(event_code)

    print(f"{student_id} numaralı öğrenci {event_code} etkinliğine kaydedildi.")
    return True


def cancel_registration(student_id, event_code):
    """Kaydı iptal eder. Başarılıysa True, değilse False döndürür."""
    if event_code not in events or student_id not in students:
        print("Geçersiz öğrenci veya etkinlik.")
        return False

    if student_id not in events[event_code]["participants"]:
        print("Öğrenci bu etkinliğe kayıtlı değil.")
        return False

    events[event_code]["participants"].discard(student_id)
    students[student_id]["events"].discard(event_code)

    print("Kayıt iptal edildi.")
    return True


def list_events():
    return list(events.values())
