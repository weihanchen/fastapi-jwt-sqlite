#!/usr/bin/env python3
"""
FastAPI JWT SQLite 專案 API 測試腳本
"""

import requests
import json
import time

# API 基礎 URL
BASE_URL = "http://localhost:8080"

def test_health_check():
    """測試健康檢查端點"""
    print("🔍 測試健康檢查...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"狀態碼: {response.status_code}")
        print(f"回應: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ 健康檢查失敗: {e}")
        return False

def test_root_endpoint():
    """測試根目錄端點"""
    print("\n🏠 測試根目錄端點...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"狀態碼: {response.status_code}")
        print(f"回應: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ 根目錄測試失敗: {e}")
        return False

def test_user_registration():
    """測試使用者註冊"""
    print("\n📝 測試使用者註冊...")
    try:
        user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "full_name": "測試使用者",
            "password": "password123"
        }
        response = requests.post(
            f"{BASE_URL}/auth/register",
            json=user_data
        )
        print(f"狀態碼: {response.status_code}")
        if response.status_code == 201:
            print("✅ 使用者註冊成功")
            print(f"回應: {response.json()}")
            return True
        else:
            print(f"❌ 使用者註冊失敗: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 使用者註冊測試失敗: {e}")
        return False

def test_user_login():
    """測試使用者登入"""
    print("\n🔑 測試使用者登入...")
    try:
        login_data = {
            "username": "testuser",
            "password": "password123"
        }
        response = requests.post(
            f"{BASE_URL}/auth/login",
            data=login_data
        )
        print(f"狀態碼: {response.status_code}")
        if response.status_code == 200:
            print("✅ 使用者登入成功")
            token_data = response.json()
            print(f"權杖類型: {token_data['token_type']}")
            print(f"存取權杖: {token_data['access_token'][:50]}...")
            return token_data['access_token']
        else:
            print(f"❌ 使用者登入失敗: {response.text}")
            return None
    except Exception as e:
        print(f"❌ 使用者登入測試失敗: {e}")
        return None

def test_protected_endpoint(token):
    """測試受保護的端點"""
    print("\n🛡️ 測試受保護的端點...")
    if not token:
        print("❌ 沒有有效的權杖")
        return False
    
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
        print(f"狀態碼: {response.status_code}")
        if response.status_code == 200:
            print("✅ 受保護端點存取成功")
            print(f"使用者資訊: {response.json()}")
            return True
        else:
            print(f"❌ 受保護端點存取失敗: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 受保護端點測試失敗: {e}")
        return False

def test_create_post(token):
    """測試建立文章"""
    print("\n📝 測試建立文章...")
    if not token:
        print("❌ 沒有有效的權杖")
        return False
    
    try:
        headers = {"Authorization": f"Bearer {token}"}
        post_data = {
            "title": "測試文章",
            "content": "這是一篇測試文章的內容。",
            "is_published": True
        }
        response = requests.post(
            f"{BASE_URL}/posts/",
            json=post_data,
            headers=headers
        )
        print(f"狀態碼: {response.status_code}")
        if response.status_code == 201:
            print("✅ 文章建立成功")
            print(f"文章資訊: {response.json()}")
            return True
        else:
            print(f"❌ 文章建立失敗: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 文章建立測試失敗: {e}")
        return False

def test_get_posts():
    """測試取得文章列表"""
    print("\n📚 測試取得文章列表...")
    try:
        response = requests.get(f"{BASE_URL}/posts/")
        print(f"狀態碼: {response.status_code}")
        if response.status_code == 200:
            posts = response.json()
            print(f"✅ 成功取得 {len(posts)} 篇文章")
            for post in posts:
                print(f"  - {post['title']} (ID: {post['id']})")
            return True
        else:
            print(f"❌ 取得文章列表失敗: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 取得文章列表測試失敗: {e}")
        return False

def main():
    """主測試函數"""
    print("🚀 開始 FastAPI JWT SQLite 專案 API 測試")
    print("=" * 50)
    
    # 等待服務啟動
    print("⏳ 等待服務啟動...")
    time.sleep(5)
    
    # 執行測試
    tests = [
        ("健康檢查", test_health_check),
        ("根目錄端點", test_root_endpoint),
        ("使用者註冊", test_user_registration),
        ("使用者登入", test_user_login),
    ]
    
    results = {}
    token = None
    
    for test_name, test_func in tests:
        if test_name == "使用者登入":
            result = test_func()
            if result:
                token = result
                results[test_name] = True
            else:
                results[test_name] = False
        else:
            results[test_name] = test_func()
    
    # 如果有權杖，測試受保護的端點
    if token:
        results["受保護端點"] = test_protected_endpoint(token)
        results["建立文章"] = test_create_post(token)
    
    results["取得文章列表"] = test_get_posts()
    
    # 顯示測試結果摘要
    print("\n" + "=" * 50)
    print("📊 測試結果摘要")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ 通過" if result else "❌ 失敗"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n總計: {passed}/{total} 項測試通過")
    
    if passed == total:
        print("🎉 所有測試都通過了！")
    else:
        print("⚠️ 部分測試失敗，請檢查服務狀態")

if __name__ == "__main__":
    main()
