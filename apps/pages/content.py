"""Landing page content that is structured data rather than prose.

Statuses describe plans, not available functionality. Update them when a phase is accepted.
"""

from dataclasses import dataclass
from typing import Literal

from django.utils.functional import Promise
from django.utils.translation import gettext_lazy as _

ModuleStage = Literal["first_version", "later"]
StepState = Literal["in_progress", "planned"]


@dataclass(frozen=True)
class PlannedModule:
    icon: str
    title: Promise
    description: Promise
    stage: ModuleStage


@dataclass(frozen=True)
class RoadmapStep:
    title: Promise
    state: StepState


PLANNED_MODULES: tuple[PlannedModule, ...] = (
    PlannedModule(
        icon="library",
        title=_("Academic Library"),
        description=_(
            "Notes, summaries and exercises shared by students, organised by university, "
            "programme and subject, and reviewed before publication."
        ),
        stage="first_version",
    ),
    PlannedModule(
        icon="award",
        title=_("Scholarships and Opportunities"),
        description=_(
            "Scholarships, Erasmus+ programmes, internships and competitions, checked against "
            "official sources and with clear deadlines."
        ),
        stage="first_version",
    ),
    PlannedModule(
        icon="chat",
        title=_("Student Community"),
        description=_(
            "Questions and answers organised by subject, with clear rules and human moderation."
        ),
        stage="first_version",
    ),
    PlannedModule(
        icon="users",
        title=_("Study Groups"),
        description=_("Groups for studying a subject together and planning study sessions."),
        stage="later",
    ),
    PlannedModule(
        icon="compass",
        title=_("Mentorship"),
        description=_(
            "Voluntary guidance from more experienced students, with safety and privacy at "
            "its centre."
        ),
        stage="later",
    ),
    PlannedModule(
        icon="sparkle",
        title=_("AI Assistant"),
        description=_(
            "Help with understanding, summarising and revising material, with safeguards for "
            "academic integrity."
        ),
        stage="later",
    ),
)

# Mirrors the MVP phases in docs/ROADMAP.md, without dates.
ROADMAP_STEPS: tuple[RoadmapStep, ...] = (
    RoadmapStep(_("Platform foundations"), "in_progress"),
    RoadmapStep(_("Accounts and academic structure"), "planned"),
    RoadmapStep(_("Opportunities and moderation"), "planned"),
    RoadmapStep(_("Academic library"), "planned"),
    RoadmapStep(_("Closed pilot with a small group of students"), "planned"),
    RoadmapStep(_("Subject questions and answers"), "planned"),
)
