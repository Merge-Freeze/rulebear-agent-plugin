from shop.shipping import is_delivered, tracking_url


def test_tracking_url_holds_the_parcel():
    assert tracking_url("P7") == "https://track.example.com/P7"


def test_parcel_is_delivered():
    assert is_delivered("P7")
