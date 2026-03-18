GREETINGS = {
    "en": "Hello",
    "ko": "안녕하세요",
    "ja": "こんにちは",
    "es": "Hola",
}

def greet(name, lang="en"):
    """사용자에게 인사를 출력하는 함수 (다국어 지원)"""
    greeting = GREETINGS.get(lang, GREETINGS["en"])
    return f"{greeting}, {name} from GitHub Connector"

if __name__ == "__main__":
    print(greet("GitHub", "ko"))
    print(greet("GitHub", "en"))
    print(greet("GitHub", "ja"))
