from __future__ import annotations

from engines.features.modules.xg_features import XGFeatures
from engines.features.modules.form_features import FormFeatures
from engines.features.modules.style_features import StyleFeatures
from engines.features.modules.context_features import ContextFeatures


class FeatureEngine:

    def __init__(self):

        self.xg = XGFeatures()
        self.form = FormFeatures()
        self.style = StyleFeatures()
        self.context = ContextFeatures()

    def extract(self):

        return {
            "xg": self.xg.build(),
            "form": self.form.build(),
            "style": self.style.build(),
            "context": self.context.build(),
        }
