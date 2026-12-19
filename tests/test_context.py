from markdown_it.token import Token

from mdformat.renderer import DEFAULT_RENDERERS, RenderTreeNode
from mdformat.renderer._context import RenderContext, _render_inline_as_text


def render_fake_syntax(node, ctx):
    return "blaa"


def test_with_default_renderer_for():
    original_renderers = {
        "fake_syntax": render_fake_syntax,
        "fake_syntax_2": render_fake_syntax,
    }
    ctx = RenderContext(
        renderers=original_renderers, postprocessors={}, options={}, env={}
    )
    ctx_2 = ctx.with_default_renderer_for("fake_syntax", "paragraph")
    assert ctx_2.renderers == {
        "fake_syntax_2": render_fake_syntax,
        "paragraph": DEFAULT_RENDERERS["paragraph"],
    }


def test_render_inline_as_text_preserves_text_special():
    img_token = Token(
        type="image",
        tag="img",
        nesting=0,
        children=[
            Token(type="text", tag="", nesting=0, content="a "),
            Token(
                type="text_special",
                tag="",
                nesting=0,
                content="*",
                markup=r"\*",
                info="escape",
            ),
            Token(type="text", tag="", nesting=0, content=" b "),
            Token(
                type="text_special",
                tag="",
                nesting=0,
                content="&",
                markup="&amp;",
                info="entity",
            ),
            Token(type="text", tag="", nesting=0, content=" c"),
        ],
    )
    node = RenderTreeNode([img_token]).children[0]
    ctx = RenderContext(
        renderers=DEFAULT_RENDERERS,
        postprocessors={},
        options={},
        env={"used_refs": set()},
    )
    assert _render_inline_as_text(node, ctx) == "a * b & c"
