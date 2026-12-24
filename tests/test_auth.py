from app.core.security import create_access_token

#test login sans credentials 
def test_login_without_credentials(client):
    response = client.post("/auth/login", data={})

    assert response.status_code == 422
    
#test login avec identifiants incorrects
def test_login_with_wrong_credentials(client):
    response = client.post(
        "/auth/login",
        data={
            "username": "wrong@gmail.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    

#test login avec email inconnu
def test_login_with_unknown_email(client):
    response = client.post(
        "/auth/login",
        data={
            "username": "unknown@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 401
    
#test login sans token 
def test_access_users_without_token(client):
    response = client.get("/utilisateurs/")

    assert response.status_code == 401
    

#test login with token invalid 
def test_access_users_with_invalid_token(client):
    response = client.get(
        "/utilisateurs/",
        headers={
            "Authorization": "Bearer fake-token-123"
        }
    )

    assert response.status_code == 401

#test login with token valid but role not authorized
def test_livreur_cannot_access_users(client):
    token = create_access_token({
        "sub": "2",
        "role": "LIVREUR"
    })

    response = client.get(
        "/utilisateurs/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 403