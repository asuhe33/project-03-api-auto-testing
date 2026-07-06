"""AI-powered test failure analyzer.

Analyzes API test failures and suggests root causes and fixes.
Works in offline mode with rule-based analysis, and optionally
integrates with LLM APIs for deeper insights.
"""

import json
from typing import Optional


class TestFailureAnalyzer:
    """Analyzes test failures and provides AI-suggested fixes."""

    COMMON_FAILURES = {
        400: {
            "title": "Bad Request",
            "possible_causes": [
                "Malformed request payload (missing required fields)",
                "Invalid data types in request body",
                "Schema validation failure",
            ],
            "suggested_fixes": [
                "Verify all required fields are present in the payload",
                "Check field types match the API specification",
                "Validate JSON structure against the API schema",
            ],
        },
        401: {
            "title": "Unauthorized",
            "possible_causes": [
                "Missing or expired authentication token",
                "Invalid API key",
                "Incorrect authentication header format",
            ],
            "suggested_fixes": [
                "Ensure valid auth token is included in request headers",
                "Check token expiration and refresh if needed",
                "Verify Authorization header format: 'Bearer <token>'",
            ],
        },
        403: {
            "title": "Forbidden",
            "possible_causes": [
                "User lacks required permissions",
                "Resource access restricted",
                "Rate limiting triggered",
            ],
            "suggested_fixes": [
                "Check if the API key has the required scopes",
                "Verify the resource is accessible to the current user",
                "Add delay between requests if rate-limited",
            ],
        },
        404: {
            "title": "Not Found",
            "possible_causes": [
                "Resource ID does not exist",
                "Incorrect API endpoint URL",
                "Resource has been deleted",
            ],
            "suggested_fixes": [
                "Verify the resource ID exists before querying",
                "Double-check the endpoint URL path",
                "Create the resource first if testing GET on non-existent data",
            ],
        },
        422: {
            "title": "Unprocessable Entity",
            "possible_causes": [
                "Validation error in request payload",
                "Invalid field values (out of range, wrong format)",
                "Missing conditional required fields",
            ],
            "suggested_fixes": [
                "Check field value constraints (min/max length, range)",
                "Verify data format (email, date, UUID patterns)",
                "Review API documentation for conditional requirements",
            ],
        },
        429: {
            "title": "Too Many Requests",
            "possible_causes": [
                "Rate limit exceeded",
                "Too many requests in short time window",
                "Concurrent test executions hitting the same endpoint",
            ],
            "suggested_fixes": [
                "Add delays between test cases (time.sleep)",
                "Implement exponential backoff",
                "Reduce parallel test execution count",
            ],
        },
        500: {
            "title": "Internal Server Error",
            "possible_causes": [
                "Server-side exception or crash",
                "Database connection failure",
                "Unhandled edge case in server logic",
            ],
            "suggested_fixes": [
                "Check server logs for stack traces",
                "Verify the test payload doesn't trigger edge cases",
                "Retry after server recovers (transient error)",
            ],
        },
        502: {
            "title": "Bad Gateway",
            "possible_causes": [
                "Upstream service unavailable",
                "Proxy/gateway configuration issue",
                "Network connectivity problem",
            ],
            "suggested_fixes": [
                "Check upstream service health status",
                "Retry after infrastructure stabilizes",
                "Verify network connectivity between services",
            ],
        },
        503: {
            "title": "Service Unavailable",
            "possible_causes": [
                "Server overloaded or under maintenance",
                "Deployment in progress",
                "Infrastructure scaling event",
            ],
            "suggested_fixes": [
                "Wait and retry with exponential backoff",
                "Check service status page for maintenance windows",
                "Consider circuit breaker pattern for tests",
            ],
        },
    }

    def __init__(self, use_llm: bool = False, api_key: Optional[str] = None):
        self.use_llm = use_llm
        self.api_key = api_key

    def analyze_failure(
        self,
        endpoint: str,
        method: str,
        status_code: int,
        response_body: str,
        request_payload: Optional[dict] = None,
    ) -> dict:
        """Analyze a test failure and return diagnosis."""
        analysis = {
            "endpoint": f"{method.upper()} {endpoint}",
            "status_code": status_code,
            "status_name": self.COMMON_FAILURES.get(status_code, {}).get(
                "title", "Unknown"
            ),
            "severity": "high" if status_code >= 500 else "medium",
        }

        if status_code in self.COMMON_FAILURES:
            failure = self.COMMON_FAILURES[status_code]
            analysis["possible_causes"] = failure["possible_causes"]
            analysis["suggested_fixes"] = failure["suggested_fixes"]
        else:
            analysis["possible_causes"] = ["Unrecognized status code"]
            analysis["suggested_fixes"] = ["Review API documentation"]

        # Specific analysis based on endpoint
        if "post" in endpoint.lower() and status_code in (400, 422):
            analysis["suggested_fixes"].append(
                "For POST operations, verify the request body matches the expected schema"
            )
        if "delete" in endpoint.lower() and status_code == 404:
            analysis["suggested_fixes"].insert(
                0, "The resource may have already been deleted by a previous test"
            )

        return analysis


def format_analysis_report(analyses: list) -> str:
    """Format failure analyses into a readable HTML report section."""
    if not analyses:
        return "<p>✅ All tests passed — no failures to analyze.</p>"

    html = '<div class="ai-analysis">\n'
    html += "<h3>🤖 AI Failure Analysis</h3>\n"
    html += '<table>\n<tr><th>Endpoint</th><th>Status</th><th>Possible Causes</th><th>Suggested Fixes</th></tr>\n'

    for a in analyses:
        causes = "<br>".join(a.get("possible_causes", []))
        fixes = "<br>".join(a.get("suggested_fixes", []))
        html += f"<tr><td>{a['endpoint']}</td>"
        html += f"<td>{a['status_code']} {a['status_name']}</td>"
        html += f"<td>{causes}</td><td>{fixes}</td></tr>\n"

    html += "</table>\n</div>\n"
    return html
