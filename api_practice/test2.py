from patch_user import app

client = app.test_client()

res = client.patch("/teachers/1", json={"salary": 50000})

print(res.status_code)
print(res.get_json())