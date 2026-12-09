from pydantic import BaseModel, Field

class SourceRef(BaseModel):
    file: str
    locator: str                  # e.g., "p12" or "s4"
    excerpt: str | None = None

class PainPoint(BaseModel):
    text: str
    category: str | None = None
    impact_hint: str = Field("med", regex="^(low|med|high)$")
    effort_hint: str = Field("med", regex="^(low|med|high)$")
    evidence: str | None = None
    source_ref: SourceRef

class CurrentTool(BaseModel):
    name: str
    purpose: str | None = None
    adoption_level: str | None = Field(None, regex="^(pilot|partial|full)$")
    issues: list[str] = Field(default_factory=list)
    source_ref: SourceRef

class ProcessStep(BaseModel):
    process_name: str
    step: str
    owners: list[str] = Field(default_factory=list)
    systems: list[str] = Field(default_factory=list)
    slas: str | None = None
    risks: list[str] = Field(default_factory=list)
    source_ref: SourceRef

class Metric(BaseModel):
    name: str
    value: str | None = None
    timeframe: str | None = None
    owner: str | None = None
    source_ref: SourceRef

class Opportunity(BaseModel):
    area: str
    description: str
    impact_hint: str = Field("med", regex="^(low|med|high)$")
    effort_hint: str = Field("med", regex="^(low|med|high)$")
    dependencies: list[str] = Field(default_factory=list)
    source_ref: SourceRef

class ExtractionResult(BaseModel):
    chunks_used: list[str] = Field(default_factory=list)
    pain_points: list[PainPoint] = Field(default_factory=list)
    current_tools: list[CurrentTool] = Field(default_factory=list)
    processes: list[ProcessStep] = Field(default_factory=list)
    metrics: list[Metric] = Field(default_factory=list)
    opportunities: list[Opportunity] = Field(default_factory=list)
