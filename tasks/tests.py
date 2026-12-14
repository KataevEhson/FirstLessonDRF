from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Task


class TaskTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user('student', password='test-only')
        self.client.force_login(self.user)

    def test_login(self):
        self.client.logout()
        self.assertEqual(self.client.get('/').status_code, 403)
        self.assertEqual(self.client.post('/accounts/login/', {
            'username': 'student', 'password': 'test-only'
        }, format='json').status_code, 200)
        self.assertEqual(self.client.get('/', HTTP_ACCEPT='text/html').status_code, 200)

    def test_crud(self):
        data = {'title': 'hello', 'description': 'test', 'user': self.user.pk}
        response = self.client.post('/', data, format='json')
        self.assertEqual(response.status_code, 201)
        url = f"/{response.data['id']}/"
        self.assertEqual(self.client.get(url).data['title'], 'hello')
        self.assertEqual(self.client.put(url, dict(data, title='updated')).status_code, 200)
        self.assertEqual(self.client.patch(url, {'title': 'edited'}).data['title'], 'edited')
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_filters_and_pages(self):
        for i in range(4):
            task = Task.objects.create(title=str(i), user=self.user, completed=i == 3)
        page = self.client.get('/').data
        self.assertEqual(len(page['results']), 3)
        self.assertIn('offset=3', page['next'])
        self.assertEqual(self.client.get('/?offset=3').data['results'][0]['id'], task.id)
        self.assertEqual(self.client.get('/?completed=true').data['count'], 1)
        self.assertEqual(self.client.get(f'/?id={task.id}').data['count'], 1)
