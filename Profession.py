from pyscript import document, when  # type:ignore
from js import window  # type:ignore


# -------------------------
#  คลาสแม่
# -------------------------
class Profession:
    def __init__(self, name, sound_text="", display_text=""):
        self.name = name
        self.sound_text = sound_text
        self.display_text = display_text

    def speak(self):
        window.speechSynthesis.cancel()
        utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
        utterance.lang = "th-TH"
        window.speechSynthesis.speak(utterance)

    def work(self):
        self.speak()
        return self.display_text


# -------------------------
#  คลาสลูก
# -------------------------
class Doctor(Profession):
    def __init__(self):
        super().__init__(
            "หมอ",
            "เดี๋ยวหมอตรวจให้นะครับ",
            "🩺 คุณหมอกำลังตรวจคนไข้"
        )


class Teacher(Profession):
    def __init__(self):
        super().__init__(
            "ครู",
            "นักเรียนเปิดหนังสือหน้า 10 ค่ะ",
            "📚 คุณครูกำลังสอนหนังสือ"
        )


class Chef(Profession):
    def __init__(self):
        super().__init__(
            "เชฟ",
            "วันนี้เราจะทำผัดไทยกันครับ",
            "👨‍🍳 เชฟกำลังทำอาหาร"
        )


class Police(Profession):
    def __init__(self):
        super().__init__(
            "ตำรวจ",
            "กรุณาหยุดรถเพื่อตรวจสอบครับ",
            "👮 ตำรวจกำลังปฏิบัติหน้าที่"
        )


# -------------------------
#  Event ปุ่มกด
# -------------------------
@when("click", "#btn_sound")
def play_job(event):
    choice = document.getElementById("job_selector").value

    job_map = {
        "doctor": Doctor,
        "teacher": Teacher,
        "chef": Chef,
        "police": Police
    }

    if choice in job_map:
        job = job_map[choice]()
        result = job.work()
        document.getElementById("output_display").innerText = result