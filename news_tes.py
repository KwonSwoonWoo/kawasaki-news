import feedparser
import schedule
import time
from datetime import datetime
import urllib.parse

def get_kawasaki_news():
    # 1. 검색어 설정 (영문, 국문 포함)
    query = 'kawasaki OR 가와사키'
    encoded_query = urllib.parse.quote(query)
    
    # 2. 구글 뉴스 RSS URL (최신순 검색 결과)
    url = f"https://news.google.com/rss/search?q={encoded_query}&hl=ko&gl=KR&ceid=KR:ko"
    
    # 3. 뉴스 데이터 파싱
    feed = feedparser.parse(url)
    
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"\n=== [{now}] Kawasaki 뉴스 업데이트 ===")
    
    # 상위 5개 뉴스 URL 출력
    for entry in feed.entries[:5]:
        print(f"제목: {entry.title}")
        print(f"링크: {entry.link}")
        print("-" * 30)

# 4. 매일 오전 10시로 예약
schedule.every().day.at("10:00").do(get_kawasaki_news)

print("뉴스 수집기가 시작되었습니다. 매일 10:00에 실행됩니다.")

# 프로그램 상시 대기
while True:
    schedule.run_pending()
    time.sleep(60)