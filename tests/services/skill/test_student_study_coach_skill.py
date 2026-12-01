"""The student-edition study coach is packaged as a discoverable builtin skill."""

from __future__ import annotations

from deeptutor.services.skill.service import BUILTIN_SKILLS_ROOT, SkillService


def test_engineering_study_coach_is_discoverable_and_readable(tmp_path) -> None:
    service = SkillService(root=tmp_path / "user-skills", builtin_root=BUILTIN_SKILLS_ROOT)

    skills = {skill.name: skill for skill in service.list_skills()}
    assert "engineering-study-coach" in skills
    assert skills["engineering-study-coach"].source == "builtin"

    content = service.read_skill_file("engineering-study-coach")
    assert "Teach one concept at a time" in content
    assert "Working from course material" in content
    assert "problem-solving-checklist.md" in content

    reference = service.read_skill_file(
        "engineering-study-coach", "references/problem-solving-checklist.md"
    )
    assert "Mathematics and numerical problems" in reference
    assert "Programming and algorithms" in reference
