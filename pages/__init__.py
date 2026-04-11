# pages/__init__.py
# Package initializer — uses lazy imports so Streamlit hot-reload works correctly.
# Each wrapper re-imports its module on every call, bypassing the sys.modules cache.

import importlib


def page_dashboard(*args, **kwargs):
    mod = importlib.import_module("pages.dashboard")
    importlib.reload(mod)
    return mod.page_dashboard(*args, **kwargs)


def page_finance(*args, **kwargs):
    mod = importlib.import_module("pages.finance")
    importlib.reload(mod)
    return mod.page_finance(*args, **kwargs)


def page_plantation(*args, **kwargs):
    mod = importlib.import_module("pages.plantation")
    importlib.reload(mod)
    return mod.page_plantation(*args, **kwargs)


def page_livestock(*args, **kwargs):
    mod = importlib.import_module("pages.livestock")
    importlib.reload(mod)
    return mod.page_livestock(*args, **kwargs)


def page_reports(*args, **kwargs):
    mod = importlib.import_module("pages.reports")
    importlib.reload(mod)
    return mod.page_reports(*args, **kwargs)


def page_workers(*args, **kwargs):
    mod = importlib.import_module("pages.workers")
    importlib.reload(mod)
    return mod.page_workers(*args, **kwargs)


def page_equipments(*args, **kwargs):
    mod = importlib.import_module("pages.equipments")
    importlib.reload(mod)
    return mod.page_equipments(*args, **kwargs)


def page_messages(*args, **kwargs):
    mod = importlib.import_module("pages.messages")
    importlib.reload(mod)
    return mod.page_messages(*args, **kwargs)


def page_notifications(*args, **kwargs):
    mod = importlib.import_module("pages.notifications")
    importlib.reload(mod)
    return mod.page_notifications(*args, **kwargs)


def page_about(*args, **kwargs):
    mod = importlib.import_module("pages.about")
    importlib.reload(mod)
    return mod.page_about(*args, **kwargs)


__all__ = [
    'page_dashboard',
    'page_finance',
    'page_plantation',
    'page_livestock',
    'page_reports',
    'page_workers',
    'page_equipments',
    'page_messages',
    'page_notifications',
    'page_about',
]
