def test_get_existed_user(client):
    """Получение существующего пользователя по ID"""
    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Ivan Ivanov",
        "age": 25,
        "male": True,
    }


def test_get_unexisted_user(client):
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_all_users(client):
    """Получение списка всех пользователей"""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Ivan Ivanov"
    assert data[1]["name"] == "Anna Petrova"


def test_create_user(client):
    """Создание нового пользователя"""
    new_user = {"name": "Sergey Sergeev", "age": 30, "male": True}
    response = client.post("/api/v1/users/", json=new_user)
    assert response.status_code == 201
    created_id = response.json()
    assert created_id == 3

    get_response = client.get(f"/api/v1/users/{created_id}")
    assert get_response.status_code == 200
    assert get_response.json() == {
        "id": 3,
        "name": "Sergey Sergeev",
        "age": 30,
        "male": True,
    }


def test_update_user(client):
    """Изменение данных пользователя"""
    response = client.put(
        "/api/v1/users/1",
        json={"name": "Ivan Updated", "age": 26},
    )
    assert response.status_code == 204

    get_response = client.get("/api/v1/users/1")
    assert get_response.status_code == 200
    assert get_response.json() == {
        "id": 1,
        "name": "Ivan Updated",
        "age": 26,
        "male": True,
    }


def test_delete_user(client):
    """Удаление пользователя"""
    response = client.delete("/api/v1/users", params={"user_id": 1})
    assert response.status_code == 204

    get_response = client.get("/api/v1/users/1")
    assert get_response.status_code == 404
