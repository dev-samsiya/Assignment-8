"""
sql_select_like.py
Provides a simple select() function which works on a list of dicts (like rows).
This is a small, explicit helper — supports:
  - selecting columns (list of names or '*' for all)
  - a 'where' filter function (callable taking a row and returning True/False)
  - ordering by a column (optional)
  - limit (optional)
"""

from typing import List, Dict, Callable, Optional

def select(
    rows: List[Dict[str, str]],
    columns: Optional[List[str]] = None,           # None or ['*'] -> all columns
    where: Optional[Callable[[Dict[str, str]], bool]] = None,
    order_by: Optional[str] = None,
    reverse: bool = False,
    limit: Optional[int] = None
) -> List[Dict[str, str]]:
    """
    Run a SELECT-like operation.
    - rows: list of dict rows
    - columns: list of columns to keep (order preserved). None or ['*'] -> all.
    - where: a function(row) -> bool for filtering. If None, keep all.
    - order_by: column name to sort by (string values used; convert types first if needed)
    - reverse: if True, sort descending.
    - limit: maximum number of rows to return
    """
    # Filter
    if where:
        filtered = [r for r in rows if where(r)]
    else:
        filtered = list(rows)  # shallow copy

    # Order
    if order_by:
        # Key function: missing keys are treated as empty string
        filtered.sort(key=lambda r: r.get(order_by, ''), reverse=reverse)

    # Limit
    if limit is not None:
        filtered = filtered[:limit]

    # Project columns
    if columns is None or columns == ['*']:
        result = filtered
    else:
        result = [{col: row.get(col, None) for col in columns} for row in filtered]

    return result

# Example usage
if __name__ == '__main__':
    # sample data (could come from CSV loader)
    rows = [
        {'id': '1', 'name': 'Alice', 'age': '28'},
        {'id': '2', 'name': 'Bob',   'age': '32'},
        {'id': '3', 'name': 'Clara', 'age': '25'},
    ]

    # SELECT name, age FROM rows WHERE age > 26 ORDER BY age DESC LIMIT 2
    def where_age_gt_26(r): 
        try:
            return int(r.get('age', 0)) > 26
        except ValueError:
            return False

    print('Query result:')
    q = select(rows, columns=['name', 'age'], where=where_age_gt_26, order_by='age', reverse=True, limit=2)
    for row in q:
        print(row)

    # SELECT * FROM rows
    print('\nAll rows:')
    for row in select(rows, columns=['*']):
        print(row)
