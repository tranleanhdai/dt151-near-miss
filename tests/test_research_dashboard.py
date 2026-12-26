import pytest
from django.contrib.auth.models import Permission, User

pytestmark = pytest.mark.django_db


def login_analyst(client):
    user = User.objects.create_user('research_reader', is_staff=True)
    user.user_permissions.add(Permission.objects.get(codename='view_nearmissreport'))
    client.force_login(user)


def test_research_access(client):
    assert client.get('/dashboard/research/').status_code == 302
    user = User.objects.create_user('unauthorized', is_staff=True)
    client.force_login(user)
    assert client.get('/dashboard/research/').status_code == 403


def test_research_snapshot_and_filters(client):
    login_analyst(client)
    response = client.get('/dashboard/research/')
    assert response.status_code == 200
    assert response.context['page'].paginator.count == 95
    assert len(response.context['reconsidered']) == 12
    assert response.context['summary']['unknown_cells'] == 423
    assert len(response.context['sources']) == 37
    filtered = client.get('/dashboard/research/', {'q': 'bib175', 'theme': 'Competence'})
    assert filtered.context['page'].paginator.count == 1
    assert filtered.context['page'][0]['record_id'] == 'bib175'
    empty = client.get('/dashboard/research/', {'q': '<script>alert(1)</script>'})
    assert empty.context['page'].paginator.count == 0
    assert b'<script>alert(1)</script>' not in empty.content
    last = client.get('/dashboard/research/', {'page': '999'})
    assert last.context['page'].number == 5


def test_missing_research_is_explicit(client, settings, tmp_path):
    login_analyst(client)
    settings.BASE_DIR = tmp_path
    response = client.get('/dashboard/research/')
    assert response.status_code == 503
    assert response.context['unavailable'] is True
