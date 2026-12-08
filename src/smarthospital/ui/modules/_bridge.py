"""
modules/_bridge.py — smarthospital.application (Rol 11) Güvenli Köprü Katmanı
"""

from __future__ import annotations

import importlib
import logging
import math
from typing import Any, Callable

from smarthospital.ui.data.scenarios import VALID_CASE_TYPES, VALID_SYMPTOMS

_logger = logging.getLogger(__name__)

_ALLOWED_SYMPTOMS_SET = frozenset(VALID_SYMPTOMS)
_ALLOWED_CASE_TYPES_SET = frozenset(VALID_CASE_TYPES)

_cached_app_module: Any | None = None
_app_lookup_attempted = False
_app_status_message: str | None = None

_cached_generator_fn: Callable[[int, int], list[dict[str, Any]]] | None = None
_sim_lookup_attempted = False


def _ensure_application_module() -> Any | None:
    global _cached_app_module, _app_lookup_attempted, _app_status_message
    if _app_lookup_attempted:
        return _cached_app_module
    _app_lookup_attempted = True

    try:
        _cached_app_module = importlib.import_module("smarthospital.application.integration")
        _app_status_message = None
        return _cached_app_module
    except Exception as exc:
        _logger.warning("smarthospital.application.integration yuklenemedi (%s): %s", type(exc).__name__, exc)
        _cached_app_module = None
        missing_name = getattr(exc, "name", None)
        detail = f" ({type(exc).__name__}: {missing_name})" if missing_name else f" ({type(exc).__name__})"
        _app_status_message = (
            f"smarthospital.application.integration yüklenemedi{detail}. "
            "Ayrıntı için Flask terminal çıktısına bakın."
        )
        return None


def import_patient_generator() -> Callable[[int, int], list[dict[str, Any]]] | None:
    global _cached_generator_fn, _sim_lookup_attempted
    if _sim_lookup_attempted:
        return _cached_generator_fn
    _sim_lookup_attempted = True

    try:
        mod = importlib.import_module("smarthospital.simulation.patient_generator")
        fn = getattr(mod, "generate_patients", None)
        if callable(fn):
            _cached_generator_fn = fn
            return fn
    except Exception as exc:
        _logger.warning("smarthospital.simulation.patient_generator yuklenemedi (%s): %s", type(exc).__name__, exc)
        _cached_generator_fn = None
    return None


def _to_finite_float(value: Any, default: float) -> float:
    try:
        parsed = float(value)
        return parsed if math.isfinite(parsed) else default
    except (TypeError, ValueError):
        return default


def _to_int(value: Any, default: int) -> int:
    try:
        return int(round(float(value)))
    except (TypeError, ValueError):
        return default


def sanitize_patient(raw: dict[str, Any]) -> dict[str, Any]:
    """Hasta verisini Inference / Fuzzy sözleşmesine uygun biçimde doğrular ve temizler."""
    patient_id = str(raw.get("patient_id") or "H-000").strip()[:32]
    case_type = str(raw.get("case_type") or "acil").strip().lower()
    if case_type == "planli":
        case_type = "planlı"
    if case_type not in _ALLOWED_CASE_TYPES_SET:
        case_type = "acil"

    raw_symptoms = raw.get("symptoms") or []
    symptoms = [
        str(s).strip()
        for s in raw_symptoms
        if isinstance(s, str) and str(s).strip() in _ALLOWED_SYMPTOMS_SET
    ]

    return {
        "patient_id": patient_id,
        "case_type": case_type,
        "age": max(0, min(120, _to_int(raw.get("age"), 45))),
        "temperature": _to_finite_float(raw.get("temperature"), 36.8),
        "pulse": _to_int(raw.get("pulse"), 80),
        "pain": max(0, min(10, _to_int(raw.get("pain"), 2))),
        "systolic_bp": _to_int(raw.get("systolic_bp"), 120),
        "symptoms": symptoms,
    }


def get_map_data() -> dict[str, Any] | None:
    app_mod = _ensure_application_module()
    if app_mod is None or not callable(getattr(app_mod, "get_map_data", None)):
        return None
    try:
        data = app_mod.get_map_data()
        return data if isinstance(data, dict) else None
    except Exception as exc:
        _logger.warning("get_map_data calistirilamadi (%s): %s", type(exc).__name__, exc)
        return None


def compare_routes(
    start: str,
    goal: str,
    agent_type: str = "koordinator",
) -> dict[str, Any] | None:
    app_mod = _ensure_application_module()
    if app_mod is None or not callable(getattr(app_mod, "compare_routes", None)):
        return None
    safe_start = str(start or "").strip()[:64]
    safe_goal = str(goal or "").strip()[:64]
    if not safe_start or not safe_goal:
        return None
    safe_agent = agent_type if agent_type in {"koordinator", "robot"} else "koordinator"
    try:
        data = app_mod.compare_routes(safe_start, safe_goal, agent_type=safe_agent)
        return data if isinstance(data, dict) else None
    except Exception as exc:
        _logger.warning("compare_routes calistirilamadi (%s): %s", type(exc).__name__, exc)
        return None


def execute_scenario(
    scenario: dict[str, Any],
    depth: int = 4,
    agent_type: str = "koordinator",
) -> dict[str, Any]:
    """
    Application katmanındaki run_scenario fonksiyonunu güvenli biçimde çalıştırır.
    Application katmanı henüz ortamda yoksa kontrollü bir 'connected=False' yanıtı döner.
    """
    app_mod = _ensure_application_module()
    raw_patients = scenario.get("patients") or []
    patients = [sanitize_patient(p) for p in raw_patients if isinstance(p, dict)]

    if app_mod is None:
        return {
            "connected": False,
            "error": _app_status_message or "smarthospital.application.integration yüklenemedi.",
            "cases": [],
            "resource_game": {
                "competition": False,
                "message": "Application katmanı bekleniyor.",
                "competitors": [],
            },
        }

    safe_depth = max(1, min(8, int(depth)))
    safe_agent = agent_type if agent_type in {"koordinator", "robot"} else "koordinator"

    try:
        result = app_mod.run_scenario(patients, depth=safe_depth, agent_type=safe_agent)
        if not isinstance(result, dict):
            raise TypeError("Application yanıtı beklenen sözlük biçiminde değil.")
        result["connected"] = True
        result["error"] = None
        return result
    except Exception as exc:
        _logger.warning("run_scenario calistirilamadi (%s): %s", type(exc).__name__, exc)
        return {
            "connected": False,
            "error": f"Application katmanı çalıştırılırken hata oluştu ({type(exc).__name__}); ayrıntı terminal logunda.",
            "patient_count": len(patients),
            "cases": [],
            "resource_game": {
                "competition": False,
                "message": "Karar analizi şu anda çalıştırılamadı.",
                "competitors": [],
            },
        }