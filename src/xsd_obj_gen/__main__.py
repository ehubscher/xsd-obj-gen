import logging

import xsd_obj_gen.log

xsd_obj_gen.log.configure_logging(lvl=logging.DEBUG)

logger: logging.Logger = logging.getLogger(__name__)


def main():
    logger.debug("Hello from xsd-obj-gen!")


if __name__ == "__main__":
    main()
