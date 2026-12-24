from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from careers.models import CareerSkill, SkillQuestion
from careers.additional_question_bank import QUESTIONS

REMAINING_SKILLS = [
    "Kotlin", "Flutter", "Firebase", "Excel", "Power BI", "Tableau",
    "Statistics", "Pandas", "NumPy", "Machine Learning", "Scikit-learn",
    "TensorFlow", "PyTorch", "NLP", "LLMs", "Prompt Engineering", "AWS",
    "Azure", "Linux", "Git", "Docker", "Kubernetes", "Networking",
    "Manual Testing", "Selenium", "API Testing", "PostgreSQL", "MySQL",
    "MongoDB", "Spring Boot",
]


class Command(BaseCommand):
    help = "Validate and seed all remaining skill assessment questions"

    def handle(self, *args, **options):
        levels = ("beginner", "intermediate", "advanced")
        expected = {(skill, level): 15 for skill in REMAINING_SKILLS for level in levels}

        if len(QUESTIONS) != 1350:
            raise CommandError(
                f"Expected 1,350 questions in the bank; found {len(QUESTIONS)}."
            )

        counts = {key: 0 for key in expected}
        seen = set()

        for index, item in enumerate(QUESTIONS, start=1):
            try:
                skill = item["skill"]
                level = item["level"]
                question = item["question"].strip()
                options = item["options"]
                answer = item["correct_option"]
            except (KeyError, AttributeError) as exc:
                raise CommandError(f"Invalid question record #{index}: {exc}")

            if (skill, level) not in expected:
                raise CommandError(f"Unexpected skill/level in record #{index}: {skill}/{level}")
            if not question:
                raise CommandError(f"Blank question in record #{index}.")
            if len(options) != 4:
                raise CommandError(f"{skill}: every question must have exactly 4 options.")
            if len({str(option).strip().casefold() for option in options}) != 4:
                raise CommandError(f"{skill}: duplicate options in record #{index}.")
            if isinstance(answer, str):
                answer = {"A": 1, "B": 2, "C": 3, "D": 4}.get(answer.upper())
            if answer not in (1, 2, 3, 4):
                raise CommandError(f"Invalid correct_option in record #{index}.")
            key = (skill, level, question.casefold())
            if key in seen:
                raise CommandError(f"Duplicate question: {skill} / {level} / {question}")
            seen.add(key)
            counts[(skill, level)] += 1

        for key, expected_count in expected.items():
            if counts[key] != expected_count:
                raise CommandError(
                    f"{key[0]} must have {expected_count} {key[1]} questions; "
                    f"found {counts[key]}."
                )

        skill_objects = {
            obj.name: obj
            for obj in CareerSkill.objects.filter(name__in=REMAINING_SKILLS)
        }
        missing = sorted(set(REMAINING_SKILLS) - set(skill_objects))
        if missing:
            raise CommandError(
                "These skills are missing from CareerSkill: " + ", ".join(missing)
            )

        created = 0
        existing = 0
        with transaction.atomic():
            for item in QUESTIONS:
                answer = item["correct_option"]
                if isinstance(answer, str):
                    answer = {"A": 1, "B": 2, "C": 3, "D": 4}[answer.upper()]

                _, was_created = SkillQuestion.objects.get_or_create(
                    skill=item["skill"],
                    level=item["level"],
                    question=item["question"].strip(),
                    defaults={
                        "options": item["options"],
                        "correct_option": answer,
                        "explanation": item.get("explanation", ""),
                        "career_skill": skill_objects[item["skill"]],
                        "is_active": True,
                    },
                )
                if was_created:
                    created += 1
                else:
                    existing += 1

        self.stdout.write(self.style.SUCCESS(
            f"Question seeding complete. Created: {created}; already present: {existing}."
        ))

