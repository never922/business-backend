async def test_healthcheck(client):
    response = await client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_create_and_get_user(client):
    payload = {
        "id": 1,
        "login": "alice",
        "role": "internal",
        "last_reacted": "2024-01-01T10:00:00Z",
        "reactions": {
            "plus_one": 3,
            "minus_one": 0,
            "laugh": 1,
            "confused": 0,
            "heart": 2,
            "hooray": 0,
            "rocket": 0,
            "eyes": 0
        }
    }

    create_response = await client.post("/users", json=payload)
    assert create_response.status_code == 201

    created = create_response.json()
    assert created["id"] == 1
    assert created["login"] == "alice"
    assert created["role"] == "internal"
    assert created["reactions"]["plus_one"] == 3

    get_response = await client.get("/users/1")
    assert get_response.status_code == 200

    fetched = get_response.json()
    assert fetched["id"] == 1
    assert fetched["login"] == "alice"


async def test_list_and_update_user(client):
    payload = {
        "id": 2,
        "login": "bob",
        "role": "external",
        "last_reacted": "2024-01-01T10:00:00Z",
        "reactions": {
            "plus_one": 0,
            "minus_one": 0,
            "laugh": 0,
            "confused": 0,
            "heart": 0,
            "hooray": 0,
            "rocket": 1,
            "eyes": 1
        }
    }

    await client.post("/users", json=payload)

    list_response = await client.get("/users")
    assert list_response.status_code == 200
    users = list_response.json()
    assert len(users) == 1
    assert users[0]["login"] == "bob"

    update_payload = {
        "login": "bobby",
        "role": "admin",
        "last_reacted": "2024-02-01T10:00:00Z",
        "reactions": {
            "plus_one": 5,
            "minus_one": 1,
            "laugh": 2,
            "confused": 0,
            "heart": 4,
            "hooray": 1,
            "rocket": 3,
            "eyes": 2
        }
    }

    update_response = await client.put("/users/2", json=update_payload)
    assert update_response.status_code == 200

    updated = update_response.json()
    assert updated["login"] == "bobby"
    assert updated["role"] == "admin"
    assert updated["reactions"]["plus_one"] == 5
    assert updated["reactions"]["heart"] == 4


async def test_delete_user(client):
    payload = {
        "id": 3,
        "login": "charlie",
        "role": "external",
        "last_reacted": "2024-01-01T10:00:00Z",
        "reactions": {
            "plus_one": 0,
            "minus_one": 0,
            "laugh": 0,
            "confused": 0,
            "heart": 0,
            "hooray": 0,
            "rocket": 0,
            "eyes": 0
        }
    }

    await client.post("/users", json=payload)

    delete_response = await client.delete("/users/3")
    assert delete_response.status_code == 204

    get_response = await client.get("/users/3")
    assert get_response.status_code == 404