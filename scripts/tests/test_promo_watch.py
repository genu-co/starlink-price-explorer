import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import promo_watch as pw

AVAIL = {
    "JP": {"subscriptions": [
        {"englishDescription": "Roam - Unlimited", "customerFacingPrice": 15600, "adjustedPrice": 7800.0,
         "isoCurrencyCode": "JPY", "promoEndDate": "2026-12-31T14:59:00+00:00", "promotionReferenceId": "P1"},
        {"englishDescription": "Roam - 50GB", "customerFacingPrice": 4000, "adjustedPrice": None, "isoCurrencyCode": "JPY"}],
        "kits": [{"name": "Starlink Mini Kit", "customerFacingPrice": 34800, "adjustedPrice": 17400.0, "isoCurrencyCode": "JPY"}]},
    "FR": {"subscriptions": [{"englishDescription": "Roam - Unlimited", "customerFacingPrice": 89, "adjustedPrice": 89.0,
                              "isoCurrencyCode": "EUR"}], "kits": []},
}


def test_fetch_promos_keeps_only_discounts(monkeypatch):
    def fake_get(url):
        cc = url.rsplit("=", 1)[1]
        if cc == "XX":
            raise OSError("boom")
        return json.dumps(AVAIL[cc])
    monkeypatch.setattr(pw, "http_get", fake_get)
    subs, kits, failed = pw.fetch_promos(["JP", "FR", "XX"], {"JPY": 0.266, "EUR": 0.001524}, pause=0)
    assert [(s["country"], s["name"], s["price"]) for s in subs] == [("JP", "Roam - Unlimited", 7800.0)]
    assert subs[0]["end"] == "2026-12-31" and round(subs[0]["xaf"]) == 29323
    assert [k["country"] for k in kits] == ["JP"]
    assert failed == ["XX"]
    text = pw.fmt_promos(subs, kits, failed, {pw.promo_key(subs[0])})
    assert "🆕 JP Roam - Unlimited : 29 323 XAF" in text and "XX" in text


def test_roam_countries():
    cat = [{"invitationType": "1", "countries": [{"regionCode": "US"}]},
           {"invitationType": "8", "countries": [{"regionCode": "JP"}, {"regionCode": "BO"}]}]
    assert pw.roam_countries(cat) == ["BO", "JP"]
