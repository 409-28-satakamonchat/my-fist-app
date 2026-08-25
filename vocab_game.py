import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# จุดที่ 1: กำหนดค่าเริ่มต้นใน session_state สำหรับ ans1_val ถึง ans4_val
if "ans1_val" not in st.session_state:
    st.session_state.ans1_val = ""
if "ans2_val" not in st.session_state:
    st.session_state.ans2_val = ""
if "ans3_val" not in st.session_state:
    st.session_state.ans3_val = ""
if "ans4_val" not in st.session_state:
    st.session_state.ans4_val = ""


# 📌 ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    st.session_state.ans1_val = ""
    st.session_state.ans2_val = ""
    # จุดที่ 2: เคลียร์ค่า ans3_val และ ans4_val เมื่อเริ่มเกมใหม่
    st.session_state.ans3_val = ""
    st.session_state.ans4_val = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False


# ----------------------------------------------------
# 📌 ฟังก์ชัน MessageBox (Dialog)
# ----------------------------------------------------
@st.dialog("📊 สรุปผลการเล่นเกม")
# จุดที่ 8 (ส่วนรับพารามิเตอร์): รับค่า ans1, ans2, ans3, ans4
def show_result_dialog(ans1, ans2, ans3, ans4):
    st.balloons()
    score = 0

    # จุดที่ 3: แปลงคำตอบให้เป็นอักษรพิมพ์เล็กและตัดช่องว่าง
    u_ans1 = ans1.strip().lower()
    u_ans2 = ans2.strip().lower()
    u_ans3 = ans3.strip().lower()
    u_ans4 = ans4.strip().lower()

    # ตรวจข้อ 1: key
    if u_ans1 == "key":
        st.success("✅ ข้อ 1: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 1: ยังไม่ถูกต้อง (คุณตอบ '{u_ans1}')")

    # ตรวจข้อ 2: lemon
    if u_ans2 == "lemon":
        st.success("✅ ข้อ 2: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 2: ยังไม่ถูกต้อง (คุณตอบ '{u_ans2}')")

    # จุดที่ 4: เพิ่มการตรวจข้อ 3 (car) และข้อ 4 (mango)
    if u_ans3 == "car":
        st.success("✅ ข้อ 3: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 3: ยังไม่ถูกต้อง (คุณตอบ '{u_ans3}')")

    if u_ans4 == "mango":
        st.success("✅ ข้อ 4: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 4: ยังไม่ถูกต้อง (คุณตอบ '{u_ans4}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน")

    # จุดที่ 5: ตรวจเงื่อนไขชนะเมื่อ score == 4
    if score == 4:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ----------------------------------------------------
# 1. ปุ่มเริ่มเล่นเกม
# ----------------------------------------------------
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ 4 ข้อ
ans1 = st.text_input(
    "ข้อ 1: Open the door with a `k _ y`. 🔑",
    value=st.session_state.ans1_val,
)
ans2 = st.text_input(
    "ข้อ 2: This fruit is very sour: `l _ m _ n`. 🍋",
    value=st.session_state.ans2_val,
)
# จุดที่ 6: เพิ่มช่องรับคำตอบ ans3 และ ans4
ans3 = st.text_input(
    "ข้อ 3: He drives a red `c _ r`. 🚗",
    value=st.session_state.ans3_val,
)
ans4 = st.text_input(
    "ข้อ 4: Sweet yellow fruit: `m _ n g _`. 🥭",
    value=st.session_state.ans4_val,
)

# จุดที่ 7: อัปเดตค่าล่าสุดเข้าตัวแปรใน session_state
st.session_state.ans1_val = ans1
st.session_state.ans2_val = ans2
st.session_state.ans3_val = ans3
st.session_state.ans4_val = ans4

# 4. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# จุดที่ 8: แสดง Dialog ผลลัพธ์โดยส่งค่า ans1, ans2, ans3, ans4 เข้าไป
if st.session_state.get("is_ended", False):
    show_result_dialog(ans1, ans2, ans3, ans4)

st.divider()
st.write("นางสาวศตกมลฉัฏ ศรีสามยอด เลขที่ 28 ม.4/9")
