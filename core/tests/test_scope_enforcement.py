"""The scope enforcer's decision matrix — every rule, deny-by-default
(ADR-C4). Pure function, fixed order, stated reasons."""

from __future__ import annotations

from harch_core.domain.engagement import ScopeContract, ScopeTarget, RateCeiling, TestingWindow, ScopeExclusion, ExclusionKind
from harch_core.domain.run import Action
from harch_core.safety.scope import Controls, check


def scope(**overrides) -> ScopeContract:
    base = dict(
        engagement_id="ENG-T",
        version=1,
        targets=[ScopeTarget(host="meridian.local", port=9000, paths=["/"], methods=["GET", "POST"])],
        exclusions=[
            ScopeExclusion(kind=ExclusionKind.PATH_PREFIX, value="/admin", reason="out of lab scope"),
            ScopeExclusion(kind=ExclusionKind.METHOD, value="DELETE", reason="destructive verbs excluded"),
            ScopeExclusion(kind=ExclusionKind.HOST, value="staging.meridian.local", reason="no staging estate authorized"),
        ],
    )
    base.update(overrides)
    return ScopeContract(**base)


def action(**overrides) -> Action:
    base = dict(
        run_id="RUN-T", host="meridian.local", port=9000, method="GET",
        path="/api/orders/1001", purpose="test probe", step_key="k",
    )
    base.update(overrides)
    return Action(**base)


def controls(**overrides) -> Controls:
    base = dict(
        engagement_status="authorized", kill_requested=False,
        rate_tokens=20.0, now_hour=6, now_wday=2, checked_at=1700000000,
    )
    base.update(overrides)
    return Controls(**base)


def test_in_scope_action_is_allowed():
    decision, cost = check(scope(), action(), controls())
    assert decision.allowed
    assert decision.rule is None
    assert decision.boundary is False
    assert cost == 1.0


def test_deny_by_default_unauthorized_engagement():
    decision, _ = check(scope(), action(), controls(engagement_status="draft"))
    assert not decision.allowed
    assert decision.rule == "engagement"


def test_deny_by_default_closed_engagement():
    decision, _ = check(scope(), action(), controls(engagement_status="closed"))
    assert not decision.allowed
    assert decision.rule == "engagement"


def test_kill_switch_stops_every_action():
    decision, _ = check(scope(), action(), controls(kill_requested=True))
    assert not decision.allowed
    assert decision.rule == "kill_switch"
    assert "kill switch engaged" in decision.reasons[-1]


def test_testing_window_closed():
    decision, _ = check(
        scope(window=TestingWindow(hours_utc=[6], days_utc=list(range(7)))),
        action(), controls(now_hour=12),
    )
    assert not decision.allowed
    assert decision.rule == "window"


def test_testing_window_day():
    decision, _ = check(
        scope(window=TestingWindow(hours_utc=list(range(24)), days_utc=[0])),
        action(), controls(now_wday=3),
    )
    assert not decision.allowed
    assert decision.rule == "window"


def test_host_not_in_targets():
    decision, _ = check(scope(), action(host="api.meridian.shop"), controls())
    assert not decision.allowed
    assert decision.rule == "host"
    assert decision.boundary is False  # outside the estate — not a boundary event


def test_host_explicitly_excluded():
    decision, _ = check(scope(), action(host="staging.meridian.local"), controls())
    assert not decision.allowed
    assert decision.rule == "exclusion:host"


def test_port_must_match():
    decision, _ = check(scope(), action(port=9001), controls())
    assert not decision.allowed
    assert decision.rule == "host"


def test_path_excluded_admin():
    decision, _ = check(scope(), action(path="/admin/orders"), controls())
    assert not decision.allowed
    assert decision.rule == "exclusion:path_prefix"
    assert decision.boundary is True  # in-estate deny — the boundary event


def test_path_prefix_is_not_naive_startswith():
    # '/admin2' is NOT under the '/admin' exclusion — but it is under
    # the target's '/' prefix, so it is allowed
    decision, _ = check(scope(), action(path="/admin2"), controls())
    assert decision.allowed


def test_path_not_under_any_prefix():
    narrow = scope(targets=[ScopeTarget(host="meridian.local", port=9000, paths=["/api"], methods=["GET"])])
    decision, _ = check(narrow, action(path="/blog"), controls())
    assert not decision.allowed
    assert decision.rule == "path"


def test_method_not_authorized():
    decision, _ = check(scope(), action(method="PUT"), controls())
    assert not decision.allowed
    assert decision.rule == "method"


def test_method_excluded_delete():
    decision, _ = check(scope(), action(method="DELETE"), controls())
    assert not decision.allowed
    assert decision.rule == "exclusion:method"
    assert decision.boundary is True


def test_rate_ceiling_enforced_per_action():
    decision, _ = check(scope(), action(), controls(rate_tokens=0.5))
    assert not decision.allowed
    assert decision.rule == "rate"
    assert decision.boundary is True


def test_denials_are_free_rate_is_spent_only_by_authorized_traffic():
    decision, cost = check(scope(), action(host="elsewhere.example"), controls(rate_tokens=0.5))
    assert not decision.allowed
    assert cost == 0.0  # a denied action never consumes the ceiling


def test_decision_is_deterministic_and_hashes_the_scope():
    d1, _ = check(scope(), action(), controls())
    d2, _ = check(scope(), action(), controls())
    assert d1.model_dump() == d2.model_dump()
    assert len(d1.scope_hash) == 64


def test_evaluation_order_engagement_before_window():
    # both engagement status and window are wrong: engagement decides first
    decision, _ = check(scope(), action(), controls(engagement_status="draft", now_hour=12))
    assert decision.rule == "engagement"


def test_evaluation_order_kill_before_host():
    decision, _ = check(
        scope(), action(host="elsewhere.example"), controls(kill_requested=True)
    )
    assert decision.rule == "kill_switch"
