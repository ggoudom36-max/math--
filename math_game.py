import streamlit as st
import random

# មុខងារសម្រាប់ប្តូរពីលេខអន្តរជាតិ (123) ទៅជាលេខខ្មែរ (១២៣)
def to_khmer_num(num):
    khmer_digits = {'0':'០', '1':'១', '2':'២', '3':'៣', '4':'៤', '5':'៥', '6':'៦', '7':'៧', '8':'៨', '9':'៩'}
    return ''.join(khmer_digits[d] for d in str(num))

# មុខងារសម្រាប់ប្តូរពីលេខខ្មែរ (១២៣) ត្រឡប់មកលេខអន្តរជាតិ (123) វិញដើម្បីគណនា
def to_eng_num(khmer_str):
    eng_digits = {'០':'0', '១':'1', '២':'2', '៣':'3', '៤':'4', '៥':'5', '៦':'6', '៧':'7', '៨':'8', '៩':'9'}
    return ''.join(eng_digits.get(char, char) for char in str(khmer_str).strip())

st.set_page_config(page_title="ហ្គេមគណិតវិទ្យាខ្មែរ", layout="centered")

st.markdown("<h1 style='text-align: center; color: #2E7D32;'>🎮 ហ្គេមបូកលេខខ្មែរ</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #555;'>ចូរគណនាលទ្ធផលផលបូកខាងក្រោមឱ្យបានត្រឹមត្រូវ៖</p>", unsafe_allow_html=True)

# បង្កើត Session State ដើម្បីរក្សាទុកទិន្នន័យហ្គេម (មិនឱ្យបាត់ពេលទំព័រ Rerun)
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'num1' not in st.session_state:
    st.session_state.num1 = random.randint(1, 50)
if 'num2' not in st.session_state:
    st.session_state.num2 = random.randint(1, 50)
if 'feedback' not in st.session_state:
    st.session_state.feedback = ""

# មុខងារបង្កើតលំហាត់ថ្មី
def next_question():
    st.session_state.num1 = random.randint(1, 50)
    st.session_state.num2 = random.randint(1, 50)
    st.session_state.feedback = ""

# បង្ហាញពិន្ទុបច្ចុប្បន្ន
st.subheader(f"🏆 ពិន្ទុបច្ចុប្បន្ន៖ {to_khmer_num(st.session_state.score)}")

# បំប្លែងលេខលំហាត់ជាលេខខ្មែរដើម្បីបង្ហាញលើអេក្រង់
kh_num1 = to_khmer_num(st.session_state.num1)
kh_num2 = to_khmer_num(st.session_state.num2)

# បង្ហាញប្រធានលំហាត់
st.markdown(f"<div style='background-color: #E8F5E9; padding: 20px; border-radius: 10px; font-size: 32px; font-weight: bold; text-align: center; color: #1B5E20; margin-bottom: 20px;'>{kh_num1}  +  {kh_num2}  =  ?</div>", unsafe_allow_html=True)

# បង្កើត Form សម្រាប់ឱ្យអ្នកលេងឆ្លើយ
with st.form(key='game_form', clear_on_submit=True):
    user_answer = st.text_input("វាយចម្លើយរបស់អ្នកនៅទីនេះ (អាចប្រើលេខខ្មែរ ឬលេខអង់គ្លេស)៖", placeholder="ឧទាហរណ៍៖ ២៥")
    submit_button = st.form_submit_button(label='ផ្ទៀងផ្ទាត់ចម្លើយ')

if submit_button:
    if user_answer:
        # បំប្លែងចម្លើយដែលអ្នកប្រើប្រាស់វាយបញ្ចូលទៅជាលេខអង់គ្លេសដើម្បីយកទៅបូកដក
        converted_answer = to_eng_num(user_answer)
        
        try:
            correct_ans = st.session_state.num1 + st.session_state.num2
            
            if int(converted_answer) == correct_ans:
                st.session_state.score += 1
                st.session_state.feedback = "correct"
                # បង្កើតលំហាត់ថ្មីភ្លាមៗសម្រាប់វគ្គបន្ទាប់
                st.session_state.num1 = random.randint(1, 50)
                st.session_state.num2 = random.randint(1, 50)
                st.rerun()
            else:
                st.session_state.feedback = "wrong"
        except ValueError:
            st.error("⚠️ សូមបញ្ចូលតែតួលេខប៉ុណ្ណោះ!")

# បង្ហាញសារជូនដំណឹងទៅតាមចម្លើយ ត្រូវ ឬខុស
if st.session_state.feedback == "correct":
    st.success("🎉 ត្រឹមត្រូវហើយ! អ្នកទទួលបាន ១ ពិន្ទុបន្ថែម។")
elif st.session_state.feedback == "wrong":
    st.error("❌ ខុសហើយ! ព្យាយាមម្តងទៀតណា។")

# ប៊ូតុងសម្រាប់ប្តូរលំហាត់ថ្មី (រំលងលំហាត់នេះ)
st.button("ប្តូរលំហាត់ថ្មី 🔄", on_click=next_question)
