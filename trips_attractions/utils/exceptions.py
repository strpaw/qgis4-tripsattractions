"""Custom errors"""


class TripsAttractionsBaseException(Exception):
    """Base TripsAttraction exception"""


class LayerNotFoundException(TripsAttractionsBaseException):
    """Risen when layer is not found in QGIS project with given name"""


class MultipleLayersException(TripsAttractionsBaseException):
    """Risen when more than one layer is found in QGIS project with given name"""