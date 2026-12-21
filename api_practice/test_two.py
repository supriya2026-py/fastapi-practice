from patch_user import app
client = app.test_client()
res = client.patch("/teachers/1", json={"salary": 70000, "subject": "English"})
print(res.get_json())