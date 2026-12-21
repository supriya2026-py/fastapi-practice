from patch_user import app
client = app.test_client()
res = client.patch("/teachers/1", json={"subject": "Science"})
print(res.get_json())