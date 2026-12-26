EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Return the bake time remaining in minutes.

    :param elapsed_bake_time: int - minutes already spent baking.
    :return: int - minutes left to bake.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Return the preparation time in minutes.

    :param number_of_layers: int - number of lasagna layers.
    :return: int - minutes needed to prepare the layers.
    """
    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Return the total elapsed cooking time in minutes.

    :param number_of_layers: int - number of lasagna layers.
    :param elapsed_bake_time: int - minutes already spent baking.
    :return: int - preparation time plus bake time so far.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    