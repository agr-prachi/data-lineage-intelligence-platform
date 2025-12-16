from sqlglot import exp
from parser.sql_parser import parse_sql, get_target_table


def extract_source_tables(ast) -> set[str]:
    tables = set()

    for table in ast.find_all(exp.Table):
        if table.name:
            tables.add(table.name)

    return tables


def extract_ctes(ast) -> dict[str, exp.Expression]:
    ctes = {}

    with_expr = ast.args.get("with")
    if not with_expr:
        return ctes

    for cte in with_expr.expressions:
        ctes[cte.alias] = cte.this

    return ctes


def extract_table_aliases(ast) -> dict[str, str]:
    """
    Returns mapping like:
    { "o": "stg_orders", "c": "dim_customers" }
    """
    alias_map = {}

    for table in ast.find_all(exp.Table):
        if table.alias:
            alias_map[table.alias] = table.name

    return alias_map


def resolve_column(col, alias_map: dict[str, str]) -> str:
    if col.table:
        real_table = alias_map.get(col.table, col.table)
        return f"{real_table}.{col.name}"
    else:
        return col.name  # fallback (rare in joins)


def get_target_column_name(projection):
    if projection.alias:
        return projection.alias
    if hasattr(projection, "name"):
        return projection.name
    # fallback: strip table alias
    return projection.sql().split(".")[-1]


def extract_select_mappings(ast, target_table: str):
    """
    Returns:
    - columns: dict[target_column -> ColumnNode]
    - edges: list[LineageEdge]
    """
    from models.lineage_model import ColumnNode, LineageEdge, EdgeType

    columns = {}
    edges = []

    select = ast.find(exp.Select)
    if not select:
        return columns, edges

    for projection in select.expressions:
        # Example: amount AS order_revenue
        target_col = get_target_column_name(projection)
        target_full = f"{target_table}.{target_col}"

        columns[target_full] = ColumnNode(
            table_name=target_table,
            column_name=target_col,
            expression=projection.sql()
        )

        # Find source columns inside expression
        alias_map = extract_table_aliases(ast)

        for col in projection.find_all(exp.Column):
            source_full = resolve_column(col, alias_map)

            edges.append(
                LineageEdge(
                    source=source_full,
                    target=target_full,
                    edge_type=EdgeType.DERIVES_FROM
                )
            )

    return columns, edges


def build_lineage(sql_text: str, file_path: str):
    from models.lineage_model import TableNode, LineageGraph

    ast = parse_sql(sql_text)
    target_table = get_target_table(file_path)

    source_tables = extract_source_tables(ast)
    columns, edges = extract_select_mappings(ast, target_table)

    tables = {
        target_table: TableNode(
            table_name=target_table,
            file_path=file_path
        )
    }

    for src in source_tables:
        tables.setdefault(src, TableNode(table_name=src))

    return LineageGraph(
        tables=tables,
        columns=columns,
        edges=edges
    )
