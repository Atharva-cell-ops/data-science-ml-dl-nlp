### Configuring Logging
import logging
import os

logging.basicConfig(
    filename=os.path.join(os.path.dirname(__file__), 'app.log'),
    filemode= 'w',
    level=logging.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    force=True
)

