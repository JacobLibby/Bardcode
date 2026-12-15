import psycopg2
from config import config
from abc import ABC, abstractmethod
import hashlib
import logging
logger = logging.getLogger(__name__)


def singleton(class_):
    instances = {}
    def getinstance(*args,**kwargs):
        if class_ not in instances:
            instances[class_] = class_(*args,**kwargs)
        return instances[class_]
    return getinstance

@singleton
class playerStats():
    health = 0
    speed = 5
    strength = 0

    # mana = 0

    def __init__(self, **kwargs):
        super().__init__(**kwargs)


    pass