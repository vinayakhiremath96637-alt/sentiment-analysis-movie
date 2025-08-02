import requests
import json
import time

def test_app():
    """Test the sentiment analysis web app"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Sentiment Analysis Web App...")
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the app. Make sure it's running on http://localhost:5000")
        return False
    
    # Test 2: Positive sentiment
    print("\n2. Testing positive sentiment...")
    positive_text = "This movie was absolutely fantastic! The acting was superb and the plot was engaging."
    
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": positive_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Positive sentiment test passed:")
            print(f"   Sentiment: {data['sentiment']}")
            print(f"   Confidence: {data['confidence']:.3f}")
        else:
            print(f"❌ Positive sentiment test failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error in positive sentiment test: {e}")
        return False
    
    # Test 3: Negative sentiment
    print("\n3. Testing negative sentiment...")
    negative_text = "This was the worst movie I've ever seen. Terrible acting and confusing plot."
    
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": negative_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Negative sentiment test passed:")
            print(f"   Sentiment: {data['sentiment']}")
            print(f"   Confidence: {data['confidence']:.3f}")
        else:
            print(f"❌ Negative sentiment test failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error in negative sentiment test: {e}")
        return False
    
    # Test 4: Empty text
    print("\n4. Testing empty text...")
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": ""},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Empty text test passed (correctly rejected)")
        else:
            print(f"❌ Empty text test failed: expected 400, got {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error in empty text test: {e}")
        return False
    
    print("\n🎉 All tests passed! The app is working correctly.")
    return True

if __name__ == "__main__":
    print("Make sure the Flask app is running on http://localhost:5000")
    print("Run: python main.py")
    print("\nWaiting 3 seconds before testing...")
    time.sleep(3)
    
    success = test_app()
    if success:
        print("\n✅ App is ready to use!")
    else:
        print("\n❌ App needs attention. Check the errors above.") 