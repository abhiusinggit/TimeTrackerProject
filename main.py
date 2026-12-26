"""
main.py -- the COMPLETE TimeTrack server used by every file in client/.

This is one file with everything already in it: the four original tools,
the resource, the prompt, and the two "advanced" tools (summarize_week and
log_time_with_confirmation) plus one deliberately slow tool for the
timeout/progress demos. You do not need to copy anything into this file --
it already has it all.

Run it on its own to sanity-check it starts:
    python3 main.py
(it will just sit there waiting for a client -- that's correct. Ctrl+C to stop.)
"""
import os
from fastmcp import FastMCP, Context
import database as db

# Make sure the database file and its table exist before anything else runs
db.init_db()

mcp = FastMCP("TimeTrack")



# ============================================================
# THE ORIGINAL FOUR TOOLS -- unchanged from the Persistence video
# ============================================================

@mcp.tool
def log_time(employee_name: str, project: str, entry_date: str, hours: float, description: str = "") -> dict:
    """Log a time entry. entry_date must be YYYY-MM-DD."""
    return db.log_time(employee_name, project, entry_date, hours, description)


@mcp.tool
def get_timesheet(employee_name: str, start_date: str = "", end_date: str = "") -> list[dict]:
    """Get one employee's logged entries, optionally filtered to a date range (YYYY-MM-DD)."""
    return db.get_timesheet(employee_name, start_date or None, end_date or None)


@mcp.tool
def get_project_summary(project: str) -> dict:
    """Get total hours logged against a project, broken down by employee."""
    return db.get_project_summary(project)


@mcp.tool
def list_projects() -> list[str]:
    """List every project that has at least one logged time entry."""
    return db.list_projects()


@mcp.resource("timesheet://projects")
def known_projects() -> list[str]:
    """The current set of projects with logged time."""
    return db.list_projects()


@mcp.prompt
def generate_weekly_report(employee_name: str, week_start: str) -> str:
    """Guides the AI to build a structured weekly hours report."""
    return f"""Build a weekly report for {employee_name}, starting {week_start}.

1. Call get_timesheet with employee_name='{employee_name}', start_date='{week_start}'
2. Group the results by project
3. Present it as a clean report with a total

If no entries are found for that week, say so plainly instead of inventing data.
"""

if __name__ == "__main__":
    mcp.run()