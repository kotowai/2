import streamlit as st
import sqlite3
import datetime
import webbrowser

# 初始化数据库
def init_db():
    conn = sqlite3.connect('music_mood.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS records
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  mood TEXT,
                  content TEXT,
                  music_url TEXT,
                  create_time TEXT)''')
    conn.commit()
    conn.close()

init_db()

# 页面标题
st.title("🎵 我的音乐心情簿")

# 录入区域
st.subheader("添加今日心情")
mood = st.selectbox("选择心情", ["开心😀", "emo😔", "平静😌", "焦虑😰", "烦躁😤"])
content = st.text_area("音乐/心情描述", height=100)
music_url = st.text_input("音乐链接（可选）", placeholder="粘贴网易云/QQ音乐网页版链接")
if st.button("保存记录"):
    create_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = sqlite3.connect('music_mood.db')
    c = conn.cursor()
    c.execute("INSERT INTO records (mood, content, music_url, create_time) VALUES (?,?,?,?)",
              (mood, content, music_url, create_time))
    conn.commit()
    conn.close()
    st.success("保存成功！")

# 查看区域
st.subheader("我的心情记录")
# 按心情筛选
filter_mood = st.selectbox("筛选心情", ["全部"] + ["开心😀", "emo😔", "平静😌", "焦虑😰", "烦躁😤"])
conn = sqlite3.connect('music_mood.db')
c = conn.cursor()
if filter_mood == "全部":
    c.execute("SELECT * FROM records ORDER BY create_time DESC")
else:
    c.execute("SELECT * FROM records WHERE mood=? ORDER BY create_time DESC", (filter_mood,))
records = c.fetchall()
conn.close()

# 显示记录
for record in records:
    st.divider()
    st.write(f"**心情**：{record[1]}")
    st.write(f"**描述**：{record[2]}")
    st.write(f"**时间**：{record[4]}")
    if record[3]:  # 如果有链接
        if st.button("打开歌曲", key=record[0]):
            webbrowser.open(record[3])










import streamlit as st

# 定义回调函数（按钮点击后执行的操作）
def button_click():
    st.write("按钮被点击啦！触发了网络请求~")
    st.session_state.clicked = True

# 初始化session_state
if "clicked" not in st.session_state:
    st.session_state.clicked = False

# 添加带回调的按钮
st.button("点击我触发请求", on_click=button_click)

# 显示点击状态
if st.session_state.clicked:
    st.success("网络请求已触发，快去终端1看抓包数据！")