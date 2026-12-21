from patch_user import app
client = app.test_client()
res = client.patch("/teachers/1", json={"salary": 60000})
print(res.get_json())