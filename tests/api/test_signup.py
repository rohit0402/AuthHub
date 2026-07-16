from fastapi import status
from unittest.mock import patch

@patch("app.services.user_service.send_email_verification_task.delay")
def test_signup_success(mock_delay,client):
    response = client.post(
        "/users/signup",
        json={
            "username": "rohtak",
            "email": "rohit123sonar+test4@gmail.com",
            "password": "rohit123",
            "phone": "1234567890",
        },
    )
    print(response.status_code)
    print(response.json())
    assert response.status_code == status.HTTP_201_CREATED
    mock_delay.assert_called_once()