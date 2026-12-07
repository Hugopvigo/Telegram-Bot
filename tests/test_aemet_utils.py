from app.aemet import PROVINCIAS, format_alerta_rich, merge_alertas, search_provincia


def test_busca_provincia_sin_acentos_ni_mayusculas():
    assert search_provincia("caceres") == PROVINCIAS["Cáceres"]
    assert search_provincia("MÁLAGA") == PROVINCIAS["Málaga"]


def test_nombre_exacto_gana_y_lo_ambiguo_no_suscribe():
    assert search_provincia("Las Palmas") == PROVINCIAS["Las Palmas"]
    assert search_provincia("a") is None
    assert search_provincia("") is None


def test_merge_mezcla_fechas_con_y_sin_zona_sin_romper():
    alertas = [
        {"event": "Viento", "severity": "Moderate", "areas": ["X"], "effective": "2026-12-07T10:00:00", "expires": ""},
        {"event": "Viento", "severity": "Moderate", "areas": ["X"], "effective": "2026-12-07T09:00:00+01:00", "expires": "2026-12-08T00:00:00+01:00"},
    ]
    assert len(merge_alertas(alertas)) == 1


def test_formato_escapa_html_de_aemet():
    html = format_alerta_rich({"event": "<b>x</b>", "headline": "a & b", "areas": ["<z>"]})
    assert "<b>x</b>" not in html and "&lt;b&gt;" in html and "a &amp; b" in html and "&lt;z&gt;" in html
