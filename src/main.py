from src.common.config import load_config
from src.common.logging_utils import get_logger


logger = get_logger(__name__)


def main():
    config = load_config()

    logger.info(
        "Starting credit risk pipeline: %s",
        config["project"]["name"],
    )

    logger.info(
        "Environment: %s",
        config["environment"],
    )


if __name__ == "__main__":
    main()