from enum import Enum
from pydantic import BaseModel
from typing import Optional, List
from typing import Dict

class NodeType(str, Enum):
    TABLE = "table"
    COLUMN = "column"

class EdgeType(str, Enum):
    DERIVES_FROM = "derives_from"
    AGGREGATES = "aggregates"
    JOINS_ON = "joins_on"
    UNKNOWN = "unknown"

class TableNode(BaseModel):
    table_name: str
    db_schema: Optional[str] = None
    database: Optional[str] = None
    file_path: Optional[str] = None  # source SQL file

    def full_name(self) -> str:
        parts = [self.database, self.schema, self.table_name]
        return ".".join([p for p in parts if p])

class ColumnNode(BaseModel):
    table_name: str
    column_name: str
    expression: Optional[str] = None  # SQL expression if derived
    data_type: Optional[str] = None

    def full_name(self) -> str:
        return f"{self.table_name}.{self.column_name}"

class LineageEdge(BaseModel):
    source: str  # full_name
    target: str  # full_name
    edge_type: EdgeType = EdgeType.UNKNOWN
    confidence: float = 1.0  # deterministic edges = 1.0

class SemanticMatch(BaseModel):
    source_column: str
    matched_column: str
    similarity_score: float

class LineageGraph(BaseModel):
    tables: Dict[str, TableNode]
    columns: Dict[str, ColumnNode]
    edges: List[LineageEdge]
    semantic_matches: List[SemanticMatch] = []

class ImpactAnalysisContext(BaseModel):
    focus_node: str  # table or column full_name
    upstream: List[str]
    downstream: List[str]
    semantic_matches: List[SemanticMatch] = []
    sql_snippet: Optional[str] = None

class AIImpactResult(BaseModel):
    summary: str
    affected_entities: List[str]
    confidence: float
    warnings: List[str] = []
