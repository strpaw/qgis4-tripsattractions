"""Dialog for adding new country to the database."""
import os

from qgis.core import (
    QgsFeature,
    QgsMapLayer
)
from qgis.PyQt import uic
from qgis.PyQt.QtWidgets import QDialog

FORM_CLASS, _ = uic.loadUiType(
    os.path.join(os.path.dirname(__file__), "add_trip_dialog.ui")
)
from .utils.utils import (
    exception_message_decorator,
    insert_feature
)


class AddTripDialog(QDialog, FORM_CLASS):
    def __init__(self, layer: QgsMapLayer, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.layer = layer
        self.cancel_button.clicked.connect(self._close_dialog)
        self.insert_button.clicked.connect(self._insert_trip)

    def _close_dialog(self):
        self.close()

    @exception_message_decorator
    def _insert_trip(self, checked=False) -> None:
        data = {
            "name_en": self.name_en_line_edit.text().strip(),
            "name_pl": self.name_pl_line_edit.text().strip(),
            "start_date": self.start_date.date().toString("yyyy-MM-dd"),
            "end_date": self.end_date.date().toString("yyyy-MM-dd"),
        }
        insert_feature(layer=self.layer,
                       data=data)
