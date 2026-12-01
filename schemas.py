from pydantic import BaseModel, ConfigDict


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class ActionPlan(Contract):
    goal: str
    steps: list[str]
    deliverables: list[str]
    estimated_time: str


class Blueprint(Contract):
    problem_summary: str
    target_users: list[str]
    proposed_solution: str
    core_features: list[str]
    tech_stack: list[str]
    mvp_scope: str


class Task(Contract):
    item: str
    status: str


class Checklist(Contract):
    task_category: str
    checklist: list[Task]


class FormattedNotes(Contract):
    title: str
    sections: list["Section"]


class Section(Contract):
    heading: str
    points: list[str]


CONTRACTS = {
    "Action plan": ActionPlan,
    "Project blueprint": Blueprint,
    "Requirements checklist": Checklist,
    "AI summary": FormattedNotes,
}
