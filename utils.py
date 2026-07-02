import numpy as np

LOWER_RED1 = np.array([0, 120, 70], dtype=np.uint8)
UPPER_RED1 = np.array([10, 255, 255], dtype=np.uint8)

LOWER_RED2 = np.array([170, 120, 70], dtype=np.uint8)
UPPER_RED2 = np.array([179, 255, 255], dtype=np.uint8)


def get_limits():
    """Retorna os intervalos HSV para a cor vermelha."""
    return LOWER_RED1, UPPER_RED1, LOWER_RED2, UPPER_RED2