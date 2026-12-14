"""Task s5-4's official tests. They run on your pull request."""

from dockercheck import problems


def test_the_dockerfile_has_every_part_in_order():
    assert problems("Dockerfile") == []
