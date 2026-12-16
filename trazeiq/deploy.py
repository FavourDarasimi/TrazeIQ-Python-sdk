"""Command-line deploy marker runner: python -m trazeiq.deploy."""

import argparse
import os
import sys

from trazeiq import record_deployment


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Record a deployment marker in TrazeIQ for Deploy Intelligence."
    )
    parser.add_argument(
        "--release",
        required=True,
        help="Release version string (e.g. v1.4.2).",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("TRAZEIQ_API_KEY", ""),
        help="TrazeIQ Project API key (or set TRAZEIQ_API_KEY env var).",
    )
    parser.add_argument(
        "--endpoint",
        default=os.environ.get("TRAZEIQ_ENDPOINT", "https://api.trazeiq.io"),
        help="TrazeIQ API base endpoint.",
    )
    parser.add_argument(
        "--environment",
        default=os.environ.get("TRAZEIQ_ENVIRONMENT", "production"),
        help="Deployment environment (e.g. production, staging).",
    )
    parser.add_argument(
        "--status",
        default="completed",
        choices=["completed", "started", "failed", "healthy"],
        help="Deployment status.",
    )
    parser.add_argument(
        "--commit-sha",
        default=os.environ.get("GITHUB_SHA") or os.environ.get("CI_COMMIT_SHA") or "",
        help="Git commit SHA.",
    )
    parser.add_argument(
        "--commit-message",
        default="",
        help="Git commit message.",
    )
    parser.add_argument(
        "--commit-author",
        default="",
        help="Git commit author.",
    )
    parser.add_argument(
        "--commit-url",
        default="",
        help="URL to the commit on GitHub/GitLab.",
    )
    parser.add_argument(
        "--pr-url",
        default="",
        help="URL to the pull request.",
    )
    parser.add_argument(
        "--pr-title",
        default="",
        help="Title of the pull request.",
    )
    parser.add_argument(
        "--auto-resolve",
        action="store_true",
        help="Auto-resolve incidents marked in commit message.",
    )

    args = parser.parse_args()

    if not args.api_key:
        sys.stderr.write("Error: --api-key or TRAZEIQ_API_KEY environment variable is required.\n")
        sys.exit(1)

    success = record_deployment(
        release=args.release,
        environment=args.environment,
        status=args.status,
        commit_sha=args.commit_sha,
        commit_message=args.commit_message,
        commit_author=args.commit_author,
        commit_url=args.commit_url,
        pull_request_url=args.pr_url,
        pull_request_title=args.pr_title,
        auto_resolve=args.auto_resolve,
        api_key=args.api_key,
        endpoint=args.endpoint,
    )

    if success:
        sys.stdout.write(f"✓ Deployment marker for {args.release} ({args.environment}) recorded successfully.\n")
        sys.exit(0)
    else:
        sys.stderr.write(f"✗ Failed to record deployment marker for {args.release}.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
