from __future__ import annotations

from abc import ABC
from datetime import date
from typing import List, Optional


class Employee(ABC):
    """Абстрактный базовый класс сотрудника университета."""

    counter: int = 0

    def __init__(self, ss_no: int, name: str, email: str) -> None:
        self.ssNo: int = ss_no
        self.name: str = name
        self.email: str = email
        Employee.counter += 1

    def getInfo(self) -> str:
        return f"{self.name} (SSN: {self.ssNo}, email: {self.email})"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, ssNo={self.ssNo})"


class AdministrativeEmployee(Employee):
    """Административный сотрудник университета."""

    def manageFaculty(self, faculty: Faculty) -> str:
        return f"Административный сотрудник {self.name} курирует факультет '{faculty.name}'."


class ResearchAssociate(Employee):
    """Научный сотрудник университета."""

    def __init__(
        self,
        ss_no: int,
        name: str,
        email: str,
        field_of_study: str,
    ) -> None:
        super().__init__(ss_no, name, email)
        self.fieldOfStudy: str = field_of_study
        self._participations: List[Participation] = []

    def joinProject(self, project: Project, hours: int) -> Participation:
        participation = project.addParticipant(self, hours)
        self._participations.append(participation)
        return participation

    def getParticipations(self) -> List[Participation]:
        return list(self._participations)

    def getInfo(self) -> str:
        return f"{super().getInfo()}, область исследований: {self.fieldOfStudy}"


class Lecturer(ResearchAssociate):
    """Преподаватель (научный сотрудник, ведущий учебные курсы)."""

    def __init__(
        self,
        ss_no: int,
        name: str,
        email: str,
        field_of_study: str,
    ) -> None:
        super().__init__(ss_no, name, email, field_of_study)
        self._courses: List[Course] = []

    def teachCourse(self, course: Course) -> None:
        if course not in self._courses:
            self._courses.append(course)
            course.assignLecturer(self)

    def getCourses(self) -> List[Course]:
        return list(self._courses)


class Participation:
    """Ассоциативный класс участия научного сотрудника в проекте."""

    def __init__(
        self,
        research_associate: ResearchAssociate,
        project: Project,
        hours: int,
    ) -> None:
        if hours <= 0:
            raise ValueError("Количество часов должно быть положительным.")
        self.researchAssociate: ResearchAssociate = research_associate
        self.project: Project = project
        self.hours: int = hours

    def updateHours(self, hours: int) -> None:
        if hours <= 0:
            raise ValueError("Количество часов должно быть положительным.")
        self.hours = hours

    def __repr__(self) -> str:
        return (
            f"Participation(employee={self.researchAssociate.name!r}, "
            f"project={self.project.name!r}, hours={self.hours})"
        )


class Project:
    """Научный проект университета."""

    def __init__(self, name: str, start: date, end: date) -> None:
        if end < start:
            raise ValueError("Дата окончания не может быть раньше даты начала.")
        self.name: str = name
        self.start: date = start
        self.end: date = end
        self._participants: List[Participation] = []

    def addParticipant(self, ra: ResearchAssociate, hours: int) -> Participation:
        participation = Participation(ra, self, hours)
        self._participants.append(participation)
        return participation

    def getParticipants(self) -> List[Participation]:
        return list(self._participants)

    def getDurationDays(self) -> int:
        return (self.end - self.start).days


class Course:
    """Учебный курс."""

    def __init__(self, course_id: int, name: str, hours: float) -> None:
        self.id: int = course_id
        self.name: str = name
        self.hours: float = hours
        self._lecturers: List[Lecturer] = []

    def assignLecturer(self, lecturer: Lecturer) -> None:
        if lecturer not in self._lecturers:
            self._lecturers.append(lecturer)

    def getLecturers(self) -> List[Lecturer]:
        return list(self._lecturers)

    def getInfo(self) -> str:
        lecturer_names = ", ".join(l.name for l in self._lecturers) or "не назначен"
        return (
            f"Курс #{self.id} '{self.name}' ({self.hours} ч/нед.), "
            f"преподаватели: {lecturer_names}"
        )


class Institute:
    """Кафедра университета."""

    def __init__(self, name: str, address: str) -> None:
        self.name: str = name
        self.address: str = address
        self._research_associates: List[ResearchAssociate] = []

    def addResearchAssociate(self, ra: ResearchAssociate) -> None:
        if ra not in self._research_associates:
            self._research_associates.append(ra)

    def getResearchAssociates(self) -> List[ResearchAssociate]:
        return list(self._research_associates)


class Faculty:
    """Факультет университета."""

    def __init__(self, name: str, dean: Optional[Employee] = None) -> None:
        self.name: str = name
        self.dean: Optional[Employee] = dean
        self._institutes: List[Institute] = []

    def addInstitute(self, institute: Institute) -> None:
        if institute not in self._institutes:
            self._institutes.append(institute)

    def getInstitutes(self) -> List[Institute]:
        return list(self._institutes)

    def setDean(self, employee: Employee) -> None:
        self.dean = employee


class University:
    """Университет."""

    def __init__(self, name: str) -> None:
        self.name: str = name
        self._faculties: List[Faculty] = []

    def addFaculty(self, faculty: Faculty) -> None:
        if faculty not in self._faculties:
            self._faculties.append(faculty)

    def getFaculties(self) -> List[Faculty]:
        return list(self._faculties)
