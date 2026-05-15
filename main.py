#!/usr/bin/env python3
"""
Grok 커넥터 + 스킬로 만든 첫 번째 코딩 데모 프로젝트
"""

def greet(name: str = "Grok") -> str:
    return f"Hello, {name}! 🚀\n이 프로젝트는 GitHub 커넥터와 커스텀 스킬을 사용해 만들었습니다."

if __name__ == "__main__":
    print(greet())
    print("로컬에서 실행 성공! 이제 GitHub에 푼시할 준비가 되었습니다.")