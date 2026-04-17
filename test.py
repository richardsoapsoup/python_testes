import unittest
import requests
import uuid

class TestUserAPI(unittest.TestCase):
    BASE_URL = "http://localhost:8080/api/users"
    LOGIN_URL = "http://localhost:8080/api/login"

    def setUp(self):
        
        self.unique_id = str(uuid.uuid4())[:8]
        self.test_user = {
            "name": f"User {self.unique_id}",
            "email": f"test_{self.unique_id}@example.com",
            "password": "password123"
        }

    def test_01_register_success(self):
        
        response = requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        self.assertEqual(response.status_code, 201)
        self.assertIn("salvo com sucesso", response.json())

    def test_02_register_validation_error(self):
        
        invalid_user = self.test_user.copy()
        invalid_user["name"] = "Yo" 
        
        response = requests.post(f"{self.BASE_URL}/register", json=invalid_user)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), "O nome deve ter pelo menos 3 caracteres.")

    def test_03_duplicate_email(self):
        
        
        requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        
        response = requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        
        self.assertEqual(response.status_code, 400)
        self.assertIn("Email já cadastrado", response.json())

    def test_04_get_user_by_id(self):
        
        requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        
       
        all_users = requests.get(f"{self.BASE_URL}/list").json()
        user_id = all_users[-1]['id']
        
        response = requests.get(f"{self.BASE_URL}/{user_id}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['email'], self.test_user['email'])

    def test_05_get_user_not_found(self):
        
        random_uuid = str(uuid.uuid4())
        response = requests.get(f"{self.BASE_URL}/{random_uuid}")
        self.assertEqual(response.status_code, 404)

    def test_06_login_flow(self):
        
       
        requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        
        
        login_data = {"email": self.test_user['email'], "password": self.test_user['password']}
        res_ok = requests.post(self.LOGIN_URL, json=login_data)
        self.assertEqual(res_ok.status_code, 200)
       
        login_data["password"] = "errada"
        res_fail = requests.post(self.LOGIN_URL, json=login_data)
        self.assertEqual(res_fail.status_code, 401)

    def test_07_delete_user(self):
        
        requests.post(f"{self.BASE_URL}/register", json=self.test_user)
        
        all_users = requests.get(f"{self.BASE_URL}/list").json()
        user_id = all_users[-1]['id']
        
        response = requests.delete(f"{self.BASE_URL}/{user_id}")
        self.assertEqual(response.status_code, 200)
        self.assertIn("removido", response.json())

if __name__ == "__main__":
    unittest.main()