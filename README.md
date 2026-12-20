# Университетская информационная система (Лабораторная работа №10)

Учебный проект по курсу «Проектирование информационных систем» (UML-моделирование и реализация модели на Python).

## Структура репозитория

```text
.
├── diagrams/
│   ├── use_case.puml        # Диаграмма прецедентов (Use Case Diagram)
│   ├── class_diagram.puml   # Диаграмма классов (Class Diagram)
│   ├── sequence.puml        # Диаграмма последовательностей (Sequence Diagram)
│   └── activity.puml        # Диаграмма активностей (Activity Diagram)
├── src/
│   ├── models.py            # Реализация классов модели
│   └── main.py              # Точка входа (демонстрация работы)
├── screenshots/             # Скриншот выполнения программы (добавьте после запуска)
├── requirements.txt
└── README.md
```

## Диаграммы

1. **Use Case Diagram** (`diagrams/use_case.puml`) — функциональные требования единой системы «Университетская информационная система» (фокус на научно-педагогическом составе).
2. **Class Diagram** (`diagrams/class_diagram.puml`) — структура классов (`University`, `Faculty`, `Institute`, `Employee`, `AdministrativeEmployee`, `ResearchAssociate`, `Lecturer`, `Project`, `Participation`, `Course`), атрибуты, методы и отношения.
3. **Sequence Diagram** (`diagrams/sequence.puml`) — сценарий прецедента «Назначить сотрудника на проект» (`UC_AssignProject`).
4. **Activity Diagram** (`diagrams/activity.puml`) — сценарий прецедента «Вести учебный курс» (`UC_TeachCourse`).

## Согласованность модели и кода

- Все классы и отношения в `src/models.py` соответствуют диаграмме классов.
- Методы, вызываемые в `sequence.puml` и `activity.puml` (`getInstitutes`, `getResearchAssociates`, `joinProject`, `addParticipant`, `assignLecturer`, `teachCourse`), реализованы в соответствующих классах.

## Запуск проекта

Требуется Python 3.10+.

```bash
python src/main.py
```

После запуска сохраните скриншот консоли в папку `screenshots/run.png` и закоммитьте изменения в репозиторий.
