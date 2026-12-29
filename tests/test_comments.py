import ast
import re
import tokenize
from collections.abc import Iterator
from pathlib import Path

import pytest

LABEL = re.compile(
    r"(?!TODO|FIXME|HACK|XXX|NOTE)[A-Z][\w'&/.-]*(?: [\w'&/.-]+){0,4}(?<!\.)"
)
FILES = [
    path for top in ("src", "tests", "migrations") for path in Path(top).rglob("*.py")
]


def find_comments(path: Path) -> Iterator[tuple[int, str]]:
    with path.open("rb") as file:
        for token in tokenize.tokenize(file.readline):
            if token.type == tokenize.COMMENT:
                yield token.start[0], token.string.removeprefix("#").strip()
    for node in ast.walk(ast.parse(path.read_bytes())):
        match node:
            case ast.Expr(value=ast.Constant(value=str(text))):
                yield node.lineno, text.strip()


def is_allowed(text: str) -> bool:
    if text.startswith("See "):
        target = text.removeprefix("See ")
        return target.startswith("https://") or Path(target).exists()
    return LABEL.fullmatch(text) is not None


@pytest.mark.parametrize("path", FILES, ids=str)
def test_comments_only_say_where_something_is(path: Path) -> None:
    comments = dict(find_comments(path))
    broken = [
        f"{path}:{line}"
        for line, text in comments.items()
        if line - 1 in comments or not is_allowed(text)
    ]
    assert not broken, "Use one label of up to five words, or See <repo path or URL>"
