from core.plugin import BasePlugin, logger


class TemplatePlugin(BasePlugin):
    """A minimal KiraAI plugin with a tool and an XML tag."""

    async def initialize(self) -> None:
        logger.info("KiraAI plugin template initialized")

    async def terminate(self) -> None:
        """Close clients and cancel owned tasks here when adding resources."""
        logger.info("KiraAI plugin template terminated")
