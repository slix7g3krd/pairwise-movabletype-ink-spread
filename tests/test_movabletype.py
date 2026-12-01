import pytest
import imaging.movabletype as mod

CASES = [
    ("mvt_impression_warp", (1,)),
    ("mvt_ink_spread", (1,)),
    ("mvt_ink_decay", (1,)),
    ("mvt_page_grid", (1,)),
    ("mvt_glyph_version", (1,)),
    ("mvt_stroke_skeleton", (1,)),
    ("load_movabletype", (1,)),
    ("build_movabletype", (1,)),
    ("render_movabletype", (1,)),
    ("validate_movabletype", (1,)),
    ("metrics_movabletype", (1,)),
    ("audit_movabletype", (1,)),
    ("fallback_movabletype", (1,)),
    ("determinism_movabletype", (1,)),
    ("replay_movabletype", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
