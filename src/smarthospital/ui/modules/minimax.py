"""run_resource_game çıktısını UI şablonuna bağlar.
"""

from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import execute_scenario


def get_minimax_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
    depth: int = 4,
) -> dict[str, Any]:
    result = app_result if app_result is not None else execute_scenario(scenario, depth=depth)
    game = dict(result.get("resource_game") or {})
    game.setdefault("derinlik", depth)
    game.setdefault("competition", False)
    game.setdefault("competitors", [])

    return {
        "application_connected": bool(result.get("connected")),
        "application_error": result.get("error"),
        "karar_analizi": game,
        "competitors": game.get("competitors") or [],
        "cases": result.get("cases") or [],
    }