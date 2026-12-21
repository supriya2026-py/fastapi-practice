from patch_user import app
client = app.test_client()
res = client.patch("/teachers/1", json={"name": "Priya Mam", "subject": "Python", "salary": 90000})
print(res.get_json())