import logging

logger = logging.getLogger('cvm_lakehouse')
logger.setLevel(logging.DEBUG)

fh = logging.FileHandler('system.log')
fh.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)
ch.setFormatter(formatter)

logger.AddHandler(fh)
logger.AddHandler(ch)