from requests.hooks import default_hooks, HOOKS


def test_default_hooks_returns_dict():
    """Test that default_hooks returns a dictionary."""
    hooks = default_hooks()
    assert isinstance(hooks, dict)


def test_default_hooks_contains_all_events():
    """Test that all events defined in HOOKS are present as keys."""
    hooks = default_hooks()
    for event in HOOKS:
        assert event in hooks


def test_default_hooks_values_are_empty_lists():
    """Test that every key maps to a new, empty list."""
    hooks = default_hooks()
    for event, hook_list in hooks.items():
        assert isinstance(hook_list, list)
        assert len(hook_list) == 0


def test_default_hooks_returns_new_instances():
    """Test that multiple calls to default_hooks return distinct dictionary and list instances."""
    hooks1 = default_hooks()
    hooks2 = default_hooks()

    assert hooks1 is not hooks2
    for event in HOOKS:
        assert hooks1[event] is not hooks2[event]


def test_default_hooks_list_mutability():
    """Test that modifying the list in one returned dict doesn't affect another."""
    hooks1 = default_hooks()
    hooks2 = default_hooks()

    first_event = list(HOOKS)[0]
    hooks1[first_event].append(lambda x: x)

    assert len(hooks1[first_event]) == 1
    assert len(hooks2[first_event]) == 0
