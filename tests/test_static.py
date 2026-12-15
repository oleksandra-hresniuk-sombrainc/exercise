import pytest


@pytest.mark.parametrize(
    "path",
    ["/static/index.html", "/static/app.js", "/static/styles.css"],
)
def test_static_file_is_served(client, path):
    # Arrange
    url = path

    # Act
    response = client.get(url)

    # Assert
    assert response.status_code == 200


def test_index_html_is_served_as_html(client):
    # Arrange
    url = "/static/index.html"

    # Act
    response = client.get(url)

    # Assert
    assert response.headers["content-type"].startswith("text/html")
