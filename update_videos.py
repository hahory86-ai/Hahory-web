import feedparser
import json
import re
import os

# بيانات القناة
CHANNEL_ID = "UC3XucV6qIny6gCT74Tnl9IA"
RSS_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"

def get_video_id(url):
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url)
    return match.group(1) if match else None

def update_data():
    data_file = 'data.json'
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            items = json.load(f)
    except: 
        items = []

    feed = feedparser.parse(RSS_URL)
    existing_video_ids = [get_video_id(item['url']) for item in items if 'url' in item and "youtu" in item['url']]
    
    max_id = max([item.get('id', 100) for item in items]) if items else 100
    new_added = 0

    # نلف على الفيديوهات من الأقدم للأحدث ليكون الترتيب في الملف منطقي عند الإضافة
    for entry in reversed(feed.entries):
        video_id = entry.yt_videoid
        if video_id not in existing_video_ids:
            title = entry.title
            
            # تحديد القسم (Tab) تلقائياً بناءً على الكلمات المفتاحية
            tab = "minecraft" # افتراضي
            title_lower = title.lower()
            if any(word in title_lower for word in ["brawl", "براول"]):
                tab = "brawl"
            elif any(word in title_lower for word in ["hollow", "هولو", "silksong"]):
                tab = "hollow"
            
            max_id += 1
            new_item = {
                "id": max_id,
                "tab": tab,
                "type": "فيديو",
                "title": title,
                "url": f"https://youtu.be/{video_id}"
            }
            # نضع الفيديو الجديد في بداية القائمة ليظهر أولاً في الموقع
            items.insert(0, new_item)
            new_added += 1
            print(f"تمت إضافة فيديو جديد: {title}")

    if new_added > 0:
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
        print(f"نجاح! تم إضافة {new_added} فيديوهات.")
    else:
        print("لا توجد فيديوهات جديدة لإضافتها.")

if __name__ == "__main__":
    update_data()
