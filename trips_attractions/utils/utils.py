"""Utility functions for TripsAttractions plugin

This module provides helper such as decorators, interacting with layers etc.
"""
from functools import wraps
from pathlib import Path
from typing import Any

from qgis.core import (
    QgsFeature,
    QgsFeatureRequest,
    QgsMapLayer,
    QgsMapLayerType,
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


def insert_feature(layer: QgsMapLayer,
                   data: dict[str, Any]) -> None:
    """Insert a new feature into a vector layer/table.

    :param layer: The editable QGIS vector layer to which the feature will be added
    :param data: Mapping of field names to attribute values. Keys should match
            existing field names in the layer.
    :raise:
        RuntimeError if the feature cannot be added to the edit buffer or if
        committing the changes fails.
    """
    feat = QgsFeature(layer.fields())
    for key, value in data.items():
        feat.setAttribute(key, value)

    if not layer.isEditable():
        layer.startEditing()

    if not layer.addFeature(feat):
        raise RuntimeError("Failed to add feature to the edit buffer.")

    if not layer.commitChanges():
        errors = layer.commitErrors()
        layer.rollBack()
        raise RuntimeError("\n".join(errors))


def enum_table_mapping(layer: QgsMapLayer,
                       columns: tuple[str, str]) -> dict[int, str]:
    """Get mapping between primary keys and human friendly value name for enum tables (cuntries, trips)

    :param layer:
    :param columns:
    :return:
    """
    if layer.type() != QgsMapLayerType.VectorLayer:
        raise ValueError("Layer is not vector type")

    request = QgsFeatureRequest().setSubsetOfAttributes([columns[0], columns[1]], layer.fields())
    data = {
        feature[columns[1]]: feature[columns[0]]
        for feature in layer.getFeatures(request)
    }

    if not data:
        raise ValueError("No data found")

    return data


def format_image_path(img_path: Path) -> str:
    return f"{img_path.parent.name}/{img_path.name}"


def read_image(img_path: Path) -> bytes:
    with img_path.open("rb") as f:
        return f.read()
