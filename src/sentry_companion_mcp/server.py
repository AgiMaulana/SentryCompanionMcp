import json as _json

_original_dumps = _json.dumps


def _compact_dumps(obj, **kwargs):
    kwargs["separators"] = (",", ":")
    kwargs.pop("indent", None)
    return _original_dumps(obj, **kwargs)


_json.dumps = _compact_dumps

from mcp.server.mcpserver import MCPServer
from .tools.release_health import (
    get_release_health,
    get_release_adoption,
    compare_releases,
)
from .tools.issues import (
    get_release_new_issues,
    get_release_regressed_issues,
    get_issue_users,
)
from .tools.deploys import get_release_deploys
from .tools.comments import add_issue_comment

mcp = MCPServer(
    "sentry-companion",
    instructions=(
        "Sentry release health MCP. Always use these tools — never curl or manual API calls:\n"
        "- get_release_health → crash-free sessions/users, CFU, session/user counts\n"
        "- get_release_adoption → session & user adoption %\n"
        "- compare_releases → side-by-side health comparison between two releases\n"
        "- get_release_new_issues → issues first seen in a release\n"
        "- get_release_regressed_issues → issues that regressed in a release\n"
        "- get_release_deploys → deployment history for a release\n"
        "- add_issue_comment → post a comment on a Sentry issue\n"
        "- get_issue_users → list affected users across all events (deduplicated, filterable by fields)"
    ),
)

mcp.tool()(get_release_health)
mcp.tool()(get_release_adoption)
mcp.tool()(compare_releases)
mcp.tool()(get_release_new_issues)
mcp.tool()(get_release_regressed_issues)
mcp.tool()(get_release_deploys)
mcp.tool()(add_issue_comment)
mcp.tool()(get_issue_users)


def main():
    mcp.run()


if __name__ == "__main__":
    main()
