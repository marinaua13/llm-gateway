import importlib
import pkgutil
from app.llm import clients as clients_pkg


def autodiscover_clients() -> None:
    package_path = clients_pkg.__path__
    prefix = clients_pkg.__name__ + "."

    for _, module_name, is_pkg in pkgutil.iter_modules(package_path, prefix):
        if is_pkg:
            continue
        if module_name.endswith("._autodiscover"):
            continue
        importlib.import_module(module_name)
