import json

site_name = "floptropica"


def make_data():
    data = {"message": "smack my ass", "from": site_name}
    return json.dumps(data)


print(make_data())
