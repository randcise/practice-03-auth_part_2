from app import app

client = app.test_client()

# READER CANNOT CREATE
def test_reader_cannot_create():

    response = client.post(
        "/articles/?userid=4"
    )

    assert response.status_code == 403


# ADMIN CAN PUBLISH
def test_admin_can_publish():

    response = client.patch(
        "/articles/1/publish?userid=1"
    )

    assert response.status_code == 200


# EDITOR CAN PUBLISH
def test_editor_can_publish():

    response = client.patch(
        "/articles/1/publish?userid=2"
    )

    assert response.status_code == 200


# AUTHOR CANNOT PUBLISH
def test_author_cannot_publish():

    response = client.patch(
        "/articles/1/publish?userid=3"
    )

    assert response.status_code == 403


# READER CANNOT PUBLISH
def test_reader_cannot_publish():

    response = client.patch(
        "/articles/1/publish?userid=4"
    )

    assert response.status_code == 403


# AUTHOR CAN EDIT OWN ARTICLE
def test_author_can_edit_own():

    response = client.put(
        "/articles/1?userid=3"
    )

    assert response.status_code == 200


# READER CANNOT EDIT
def test_reader_cannot_edit():

    response = client.put(
        "/articles/1?userid=4"
    )

    assert response.status_code == 403


# ADMIN CAN DELETE
def test_admin_can_delete():

    response = client.delete(
        "/articles/1?userid=1"
    )

    assert response.status_code == 200


# EDITOR CANNOT DELETE
def test_editor_cannot_delete():

    response = client.delete(
        "/articles/1?userid=2"
    )

    assert response.status_code == 403


# AUTHOR CAN DELETE OWN DRAFT
def test_author_can_delete_draft():

    response = client.delete(
        "/articles/1?userid=3"
    )

    assert response.status_code == 200
