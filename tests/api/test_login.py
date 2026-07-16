from unittest.mock import patch
from fastapi import status

from app.models.user import User
from app.core.security import hash_password


@patch("app.services.user_service.reset_failed_attempts")
@patch("app.services.user_service.is_blocked", return_value=False)
def test_login_success(mock_is_blocked, mock_reset_failed_attempts, client, db):

    # ---------- Arrange ---------- adding temporarily for testing
    user = User(
        username="rohit",
        email="rohit@test.com",
        password=hash_password("rohit123"),
        is_active=True,
        role="user",
    )

    db.add(user)
    db.commit()

    response = client.post(
        "/users/login",
        data={
            "username": "rohit@test.com",
            "password": "rohit123",
        },
    )

    # ---------- Assert ----------
    assert response.status_code == status.HTTP_200_OK

    data = response.json()

    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"

    mock_reset_failed_attempts.assert_called_once()
    mock_is_blocked.assert_called_once()