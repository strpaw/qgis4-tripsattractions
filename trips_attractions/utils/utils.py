"""Utility functions for TripsAttractions plugin

This module provides helper such as decorators, interacting with layers etc.
"""
from functools import wraps

from qgis.core import (
    QgsMapLayer,
    QgsProject
)
from qgis.PyQt.QtWidgets import (
    QMessageBox,
    QWidget
)

from .exceptions import (
    LayerNotFoundException,
    MultipleLayersException
)


def exception_message_decorator(func):
    """Decorator that displays exceptions in a Qt message box."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            QMessageBox.critical(QWidget(), "Error", str(e))
    return wrapper


def get_layer(name: str) -> QgsMapLayer | Exception:
    """Return the layer based on the layer name.

    :param name: layer to be found
    :return: layer from QGIS Project corresponding to the given name
    :raise:
        LayerNotFoundException: when layer is not found with given name
        MultipleLayersException: when multiple layers are found with given name
    """
    layers: list[QgsMapLayer] = QgsProject.instance().mapLayersByName(name)

    if not layers:
        raise LayerNotFoundException(f"Layer {name} not added to the QGIS project.")

    if len(layers) > 1:
        raise MultipleLayersException(f"Found more than 1 layer with name '{name}' in the QGIS project.")

    return layers[0]
