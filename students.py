# students.py
from data_store import students, events


def add_student(student_id, name, department, grade, clubs):
    """Yeni öğrenci ekler. Başarılıysa True, değilse False döndürür."""
    if student_id in students:
        print("Bu ID zaten mevcut.")
        return False

    students[student_id] = {
        "name": name,
        "department": department,
        "grade": grade,
        "clubs": set(clubs),
        "events": set()
    }

    print(f"{student_id} numaralı öğrenci eklendi.")
    return True


def remove_student(student_id):
    """Öğrenciyi siler ve kayıtlı olduğu etkinliklerden de çıkarır."""
    if student_id not in students:
        print("Öğrenci bulunamadı.")
        return False

    # Silinen öğrenci etkinliklerin katılımcı listesinde kalmasın
    for event_code in students[student_id]["events"]:
        if event_code in events:
            events[event_code]["participants"].discard(student_id)

    del students[student_id]
    print(f"{student_id} numaralı öğrenci silindi.")
    return True


def get_student(student_id):
    return students.get(student_id)


def list_students():
    return list(students.values())
