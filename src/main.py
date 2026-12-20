from datetime import date

from models import (
    AdministrativeEmployee,
    Course,
    Employee,
    Faculty,
    Institute,
    Lecturer,
    Project,
    ResearchAssociate,
    University,
)


def main() -> None:
    print("=== Университетская информационная система (Лаб. работа №10) ===")

    # 1. Создание структуры университета
    university = University("ВГУ (Воронежский государственный университет)")
    faculty = Faculty("Факультет компьютерных наук")
    university.addFaculty(faculty)

    institute_se = Institute(
        name="Кафедра технологий обработки и защиты информации",
        address="г. Воронеж, Университетская пл., 1",
    )
    institute_pi = Institute(
        name="Кафедра программирования и информационных технологий",
        address="г. Воронеж, Университетская пл., 1, ауд. 380",
    )
    faculty.addInstitute(institute_se)
    faculty.addInstitute(institute_pi)

    # 2. Создание сотрудников
    dean = AdministrativeEmployee(
        ss_no=1001,
        name="Александр Абрамович Крыловецкий",
        email="edu@sc.vsu.ru",
    )
    faculty.setDean(dean)

    ra = ResearchAssociate(
        ss_no=1002,
        name="Петрова Анна Сергеевна",
        email="petrova@vsu.ru",
        field_of_study="Машинное обучение",
    )
    lecturer = Lecturer(
        ss_no=1003,
        name="Сидоров Алексей Петрович",
        email="sidorov@vsu.ru",
        field_of_study="Проектирование информационных систем",
    )

    institute_se.addResearchAssociate(ra)
    institute_pi.addResearchAssociate(lecturer)

    # 3. Работа с проектами (соответствует Sequence Diagram: UC_AssignProject)
    project = Project(
        name="Интеллектуальный анализ образовательных данных",
        start=date(2026, 1, 15),
        end=date(2026, 12, 20),
    )
    part_ra = ra.joinProject(project, hours=120)
    part_lecturer = lecturer.joinProject(project, hours=80)

    # 4. Работа с курсами (соответствует Activity Diagram: UC_TeachCourse)
    course = Course(
        course_id=101,
        name="Проектирование информационных систем",
        hours=4.0,
    )
    lecturer.teachCourse(course)

    # 5. Вывод результатов
    print(f"Университет: {university.name}")
    print(f"Факультет: {faculty.name}")
    print(f"Декан: {faculty.dean.getInfo() if faculty.dean else 'не назначен'}")
    print(dean.manageFaculty(faculty))
    print(f"Всего сотрудников в системе (Employee.counter): {Employee.counter}")

    print("Кафедры факультета:")
    for inst in faculty.getInstitutes():
        print(f"  - {inst.name} ({inst.address})")
        for member in inst.getResearchAssociates():
            print(f"      * {member.getInfo()}")

    print(f"Проект: '{project.name}' (длительность: {project.getDurationDays()} дн.)")
    print(f"  Участие: {part_ra}")
    print(f"  Участие: {part_lecturer}")

    print(f"{course.getInfo()}")
    print(
        f"Курсы преподавателя {lecturer.name}: "
        + ", ".join(c.name for c in lecturer.getCourses())
    )


if __name__ == "__main__":
    main()
