# pages/__init__.py
# Direct imports for all page functions.
# importlib.reload() was removed because it defeats @st.cache_resource in page
# modules (models were reloaded from disk on every navigation).

from pages.dashboard import page_dashboard
from pages.finance import page_finance
from pages.plantation import page_plantation
from pages.livestock import page_livestock
from pages.reports import page_reports
from pages.workers import page_workers
from pages.equipments import page_equipments
from pages.messages import page_messages
from pages.notifications import page_notifications
from pages.about import page_about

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
