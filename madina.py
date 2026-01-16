import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

# 1. SAHIFA SOZLAMALARI
st.set_page_config(page_title="Talabalar tahlili", layout="wide")
st.title("Talabalar odatlari va imtihon natijalari tahlili")

# 2. MA'LUMOTLARNI YUKLASH
# Fayl nomi sizning kompyuteringizdagi bilan bir xil bo'lishi kerak
data = pd.read_csv('student_habits_performance.csv')

# 3. ASOSIY HISOB-KITOBLAR (Xatolar to'g'irlangan qism)
# Avval 'wasted_time' ustunini yaratamiz, keyin undan foydalanamiz
data['wasted_time'] = data['social_media_hours'] + data['netflix_hours']

# '==' belgisi '=' ga almashtirildi (Sintaksis xatosi to'g'irlandi)
data['tarmoqdagi_vaqt'] = pd.cut(data['wasted_time'], bins=[0, 3, 6, 24], 
                                labels=["Kam (0-3s)", "O'rtacha (3-6s)", "Ko'p (6s+)"])

# Guruhlar bo'yicha o'rtacha ballni hisoblash
natija = data.groupby('tarmoqdagi_vaqt')['exam_score'].mean()

# ---------------------------------------------------------
# 1-GRAFIK: O'qish va Isrof vaqtini taqqoslash
# ---------------------------------------------------------
st.subheader("1. Tanlangan talabalarning o'qish va isrof vaqti")
tanlangan_talabalar = data.head(10)
fig1, ax1 = plt.subplots(figsize=(10, 6))
x = np.arange(len(tanlangan_talabalar))
width = 0.4

ax1.bar(x - width/2, tanlangan_talabalar['study_hours_per_day'], width, label="O'qish vaqti", color='lime')
ax1.bar(x + width/2, tanlangan_talabalar['wasted_time'], width, label='Isrof vaqti', color='red')
ax1.set_title("O'qish va isrof vaqtini taqqoslash")
ax1.set_ylabel("Soat")
ax1.legend()
ax1.grid(axis='y', linestyle='--')
st.pyplot(fig1)

# ---------------------------------------------------------
# 2-GRAFIK: Tarmoqdagi vaqtning ballga ta'siri (Bar Chart)
# ---------------------------------------------------------
st.subheader("2. Ijtimoiy tarmoq va kino vaqtining imtihon ballariga ta'siri")
fig2, ax2 = plt.subplots(figsize=(10, 7))
natija.plot(kind='bar', color=['lime', 'gold', 'red'], edgecolor='black', ax=ax2)

# Ustunlar tepasiga ballarni yozish
for i, v in enumerate(natija):
    ax2.text(i, v + 1, f"{v:.1f}", ha='center', fontsize=12, fontweight='bold')

ax2.set_ylabel("Imtihon bali (0-100)")
st.pyplot(fig2)

# --- 3-GRAFIK: Stress darajasi (Scatter Plot) ---
st.subheader("3. Ekran vaqti va Stress (Mental Health) bog'liqligi")
data['kunlik_ekran_vaqti'] = data['social_media_hours'] + data['netflix_hours']

fig3, ax3 = plt.subplots(figsize=(10, 6))
ax3.scatter(data['kunlik_ekran_vaqti'], data['mental_health_rating'], alpha=0.5, color='crimson', edgecolors='white')
ax3.set_title("Ekran vaqti va Stress darajasi bog'liqligi")
ax3.set_xlabel("Kunlik ekran vaqti (soat)")
ax3.set_ylabel("Stress darajasi (1-10)")
ax3.grid(True, linestyle='--', alpha=0.6)

st.pyplot(fig3)

# --- 4-GRAFIK: Ijtimoiy tarmoq guruhlari ---
st.subheader("4. Tarmoqdagi vaqtning imtihon natijasiga ta'siri")
data['tarmoqdagi_vaqt'] = pd.cut(data['kunlik_ekran_vaqti'], bins=[0, 3, 6, 24], labels=["Kam (0-3s)", "O'rtacha (3-6s)", "Ko'p (6s+)"])
natija = data.groupby('tarmoqdagi_vaqt')['exam_score'].mean()

fig4, ax4 = plt.subplots(figsize=(10, 7))
natija.plot(kind='bar', color=['lime', 'gold', 'red'], edgecolor='black', ax=ax4)

for i, v in enumerate(natija):
    ax4.text(i, v + 1, f"{v:.1f}", ha='center', fontsize=14, fontweight='bold')

ax4.set_ylabel("Imtihon bali (0-100)")
st.pyplot(fig4)

# --- 5-GRAFIK: Kunlik vaqt taqsimoti (Donut Chart) ---
st.subheader("5. Talabalarning kunlik o'rtacha hayot tarzi")
o_qish = data['study_hours_per_day'].mean()
ijtimoiy = data['social_media_hours'].mean()
kino = data['netflix_hours'].mean()
sleep = data['sleep_hours'].mean()
boshqa_vaqt = 24 - (o_qish + ijtimoiy + kino + sleep)

fig5, ax5 = plt.subplots(figsize=(8, 8))
qiymatlar = [o_qish, ijtimoiy, kino, sleep, boshqa_vaqt]
nomlar = ["O'qish", 'Ijtimoiy tarmoqlar', 'Kino', 'Uyqu', 'Boshqa']
ax5.pie(qiymatlar, labels=nomlar, autopct='%1.1f%%', colors=['lime', 'deepskyblue', 'red', 'gold', 'pink'])
markaziy_doira = plt.Circle((0,0), 0.70, fc='white')
fig5.gca().add_artist(markaziy_doira)

st.pyplot(fig5)