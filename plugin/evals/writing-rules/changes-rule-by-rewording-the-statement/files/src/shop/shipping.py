import requests


def tracking_url(parcel):
    return f"https://track.example.com/{parcel}"


def is_delivered(parcel):
    return requests.get(tracking_url(parcel)).json()["delivered"]
