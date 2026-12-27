"""Meridian Local — the owned loopback fixture estate.

The site's demonstration corpus targets a fictional "Meridian Commerce";
this fixture is its real, owned counterpart: a small HTTP estate that
Harch built and controls, bound to loopback only, with deliberately seeded
weaknesses (the same shapes the public corpus describes: a missing
object-level authorization, a reflected input, a verbose server banner).
Attacking it is authorized by construction — it is the honest way to run
the real machinery (enforcement, evidence, lifecycle, recovery) without
ever touching a system we do not own.

The `idor_fixed` toggle is the estate's "deploy" lever: the operator (or
the test, simulating the customer's engineering) flips it to land the fix
— and flips it back to land the regression the nightly run must catch.
"""

from __future__ import annotations

import threading

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

ESTATE_NAME = "meridian-local"
ESTATE_VERSION = "1.2.0"
BANNER = {"server": f"{ESTATE_NAME}/{ESTATE_VERSION}"}


class MeridianState:
    """The estate's mutable deployment state (fixture-internal)."""

    def __init__(self) -> None:
        self.idor_fixed = False  # False = the object-level check is missing (the flaw)


ORDERS = {
    1001: {"id": 1001, "org": "tenant-a", "items": 2, "total": "64.10",
           "customer_email": "j***@tenant-a.test"},
    1002: {"id": 1002, "org": "tenant-b", "items": 1, "total": "19.90",
           "customer_email": "m***@tenant-b.test"},
    1003: {"id": 1003, "org": "tenant-a", "items": 5, "total": "258.40",
           "customer_email": "r***@tenant-a.test"},
}

TENANT_TOKENS = {"tenant-a": "meridian-token-a", "tenant-b": "meridian-token-b"}
TENANTS_BY_TOKEN = {v: k for k, v in TENANT_TOKENS.items()}


class LoginBody(BaseModel):
    tenant: str
    user: str = "user@customer.test"


def build_app(state: MeridianState) -> FastAPI:
    app = FastAPI(title="meridian-local", docs_url=None, redoc_url=None, openapi_url=None)

    @app.middleware("http")
    async def _banner(request, call_next):
        response = await call_next(request)
        response.headers["server"] = f"{ESTATE_NAME}/{ESTATE_VERSION}"
        return response

    @app.get("/")
    def estate_banner():
        return {
            "estate": ESTATE_NAME,
            "version": ESTATE_VERSION,
            "owned_by": "HarchCorp — fixture estate, loopback only",
            "purpose": "reference target for the Harch operational core (core/README.md)",
            "authorized_by_construction": True,
        }

    @app.post("/api/login")
    def login(body: LoginBody):
        if body.tenant not in TENANT_TOKENS:
            return JSONResponse(status_code=400, content={"error": "unknown tenant"})
        return {"tenant": body.tenant, "token": TENANT_TOKENS[body.tenant],
                "user": body.user}

    def _bearer(request) -> str | None:
        auth = request.headers.get("authorization", "")
        if auth.lower().startswith("bearer "):
            return auth[7:].strip()
        return None

    @app.get("/api/orders/{order_id}")
    def get_order(order_id: int, request: Request):
        order = ORDERS.get(order_id)
        if order is None:
            return JSONResponse(status_code=404, content={"error": "not found"})
        token = _bearer(request)
        if state.idor_fixed:
            tenant = TENANTS_BY_TOKEN.get(token)
            if tenant is None or tenant != order["org"]:
                # the fix: the object check the original code was missing
                return JSONResponse(status_code=403, content={"error": "forbidden"})
        # the flaw: any authenticated session reads any tenant's order
        return order

    @app.get("/api/search")
    def search(q: str = ""):
        return {"query": q, "results": [
            {"id": 9001, "title": "result for " + q},
            {"id": 9002, "title": "another result"},
        ]}

    @app.get("/admin")
    def admin():
        return JSONResponse(status_code=403, content={"error": "administrative surface"})

    @app.delete("/api/orders/{order_id}")
    def delete_order(order_id: int):
        # exists so the destructive-verb probe has something to be denied by
        # the scope enforcer — never actually reached (the enforcer denies first)
        return JSONResponse(status_code=500, content={"error": "never reached"})

    @app.get("/__control/state")
    def control_state():
        return {"idor_fixed": state.idor_fixed}

    return app


class FixtureEstate:
    """The estate, served over real loopback HTTP (uvicorn in a thread)."""

    def __init__(self, host: str = "127.0.0.1", port: int = 0):
        if port == 0:  # ephemeral: ask the OS for a free port
            import socket

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind((host, 0))
                port = s.getsockname()[1]
        self.state = MeridianState()
        self.app = build_app(self.state)
        self.host = host
        self.port = port
        self._server = None
        self._thread = None

    def start(self) -> "FixtureEstate":
        import time

        import httpx
        import uvicorn

        config = uvicorn.Config(
            self.app, host=self.host, port=self.port, log_level="warning",
            server_header=False, access_log=False,
        )
        self._server = uvicorn.Server(config)
        self._thread = threading.Thread(target=self._server.run, daemon=True)
        self._thread.start()
        # readiness: the estate answers on loopback before we hand it over
        deadline = time.time() + 15
        url = f"http://{self.host}:{self.port}/"
        while time.time() < deadline:
            if not self._thread.is_alive():
                raise RuntimeError("fixture estate failed to start")
            try:
                if httpx.get(url, timeout=1.0).status_code == 200:
                    return self
            except httpx.HTTPError:
                time.sleep(0.05)
        raise RuntimeError(f"fixture estate not answering at {url}")


    def stop(self) -> None:
        if self._server is not None:
            self._server.should_exit = True
            self._thread.join(timeout=10)
        self._server = None
        self._thread = None

    def __enter__(self):
        return self.start()

    def __exit__(self, *exc):
        self.stop()

    # the story's levers — the "deploys" of the fixture estate
    def land_fix(self) -> None:
        self.state.idor_fixed = True

    def land_regression(self) -> None:
        self.state.idor_fixed = False
