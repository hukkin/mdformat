import pytest

from mdformat._util import is_md_equal


def test_is_md_equal():
    md1 = """
paragraph

```js
console.log()
```

paragr
"""
    md2 = """
paragraph

```js
bonsole.l()g
```

paragr"""
    assert not is_md_equal(md1, md2)
    assert is_md_equal(md1, md2, codeformatters=("js", "go"))


def test_is_md_equal__not():
    md1 = """
```js
console.log()
```

paragr

```js
console.log()
```
"""
    md2 = """
```js
bonsole.l()g
```

A different paragraph

```js
console.log()
```
"""
    assert not is_md_equal(md1, md2)
    assert not is_md_equal(md1, md2, codeformatters=("js",))


@pytest.mark.parametrize("whitespace", [" ", "\t"])
def test_is_md_equal__raw_html_code_trailing_whitespace(whitespace):
    md1 = f"<pre><code>x{whitespace}</code></pre>"
    md2 = "<pre><code>x</code></pre>"
    assert not is_md_equal(md1, md2)


@pytest.mark.parametrize("whitespace", [" ", "\t"])
def test_is_md_equal__unclosed_fence_trailing_whitespace(whitespace):
    fence = "```\nx"
    assert not is_md_equal(fence + whitespace, fence)
    assert is_md_equal(fence + whitespace, f"{fence}{whitespace}\n```\n")
