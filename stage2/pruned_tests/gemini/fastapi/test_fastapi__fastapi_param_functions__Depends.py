import pytest
from fastapi.param_functions import Depends


def sample_dependency():
    return "data"


def test_depends_default_values():
    dep = Depends()
    assert dep.dependency is None
    assert dep.use_cache is True
    assert dep.scope is None
    assert dep.max_concurrency is None


def test_depends_with_callable():
    dep = Depends(sample_dependency)
    assert dep.dependency is sample_dependency
    assert dep.use_cache is True
    assert dep.scope is None
    assert dep.max_concurrency is None


def test_depends_use_cache_false():
    dep = Depends(sample_dependency, use_cache=False)
    assert dep.dependency is sample_dependency
    assert dep.use_cache is False


@pytest.mark.parametrize("scope", ["function", "request", None])
def test_depends_scope(scope):
    dep = Depends(sample_dependency, scope=scope)
    assert dep.scope == scope


@pytest.mark.parametrize("max_concurrency", [1, 5, 100, None])
def test_depends_max_concurrency(max_concurrency):
    dep = Depends(sample_dependency, max_concurrency=max_concurrency)
    assert dep.max_concurrency == max_concurrency


def test_depends_all_arguments():
    dep = Depends(
        dependency=sample_dependency,
        use_cache=False,
        scope="request",
        max_concurrency=3,
    )
    assert dep.dependency is sample_dependency
    assert dep.use_cache is False
    assert dep.scope == "request"
    assert dep.max_concurrency == 3
