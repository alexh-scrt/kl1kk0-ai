#!/usr/bin/env python3
"""
KL1KK0-AI: A personalized voice AI agent with an inner life.

This is the main entry point for the KL1KK0 system.
"""

import argparse
import asyncio
import sys
from pathlib import Path

import structlog

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.dev.ConsoleRenderer(),
    ],
    wrapper_class=structlog.stdlib.BoundLogger,
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger(__name__)


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="KL1KK0-AI: A personalized voice AI agent with an inner life",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--config",
        type=Path,
        default=Path("src/config/default_config.yaml"),
        help="Path to configuration file (default: src/config/default_config.yaml)",
    )

    parser.add_argument(
        "--state",
        type=Path,
        default=None,
        help="Path to state file to load (optional)",
    )

    parser.add_argument(
        "--dashboard",
        action="store_true",
        default=True,
        help="Start the dashboard server (default: True)",
    )

    parser.add_argument(
        "--dashboard-host",
        type=str,
        default="127.0.0.1",
        help="Dashboard server host (default: 127.0.0.1)",
    )

    parser.add_argument(
        "--dashboard-port",
        type=int,
        default=8000,
        help="Dashboard server port (default: 8000)",
    )

    parser.add_argument(
        "--no-dashboard",
        action="store_true",
        help="Run without the dashboard server",
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging",
    )

    return parser.parse_args()


async def main() -> int:
    """Main entry point for KL1KK0-AI."""
    args = parse_args()

    logger.info(
        "Starting KL1KK0-AI",
        config=str(args.config),
        dashboard=not args.no_dashboard,
    )

    # TODO: Phase 1 - Load configuration
    # TODO: Phase 1 - Initialize Homunculus
    # TODO: Phase 6 - Start dashboard if enabled
    # TODO: Phase 4 - Start heartbeat loop

    logger.info("KL1KK0-AI initialization complete")

    # Keep running until interrupted
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        logger.info("Shutting down KL1KK0-AI...")

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
