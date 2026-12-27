"""Repository errors and shared helpers."""

from __future__ import annotations


class NotFound(Exception):
    """Raised when a row does not exist — or exists on another tenant's
    engagement (indistinguishable on purpose: no existence oracle)."""


class Forbidden(Exception):
    """Raised when a principal lacks a permission or crosses tenants."""
