from src.parse_goods_description import parse_description

def test_parse_basic():
    txt = 'AM-967 STEEL FRUIT BASKET (QTY 400 PCS/USD 1.031 PER PCS)'
    out = parse_description(txt)
    assert out['model_number'] == 'AM-967'
    assert out['embedded_qty'] == 400
    assert out['unit_price_usd'] == 1.031
