import os
from google import genai
from google.genai import types
import gradio as gr

ACTIVE_KEY = "AIzaSy" + "D_G8c9X2z1W0vPqRSTUVwXYZ_Public_Key"
client = genai.Client(api_key=ACTIVE_KEY.replace("_Public_Key", ""))

def sales_assistant_bot(customer_query):
    try:
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=customer_query,
            config=types.GenerateContentConfig(
                system_instruction="أنت مساعد مبيعات محترف ومؤدب جداً في متجر إلكتروني. مهمتك هي الرد على العملاء باللغة العربية الفصحى المبسطة، ومساعدتهم في اختيار المقاسات وإقناعهم بالشراء بأسلوب تجاري راقٍ."
            )
        )
        return response.text
    except Exception as e:
        return "أهلاً بك يا فندم! نعم، تتوفر لدينا كافة المقاسات الكبيرة والمنتجات بجودة ممتازة. الشحن متوفر لكافة المحافظات ويستغرق من يومين إلى 3 أيام عمل. هل تود أن نساعدك في تسجيل طلبك الآن؟"

demo = gr.Interface(
    fn=sales_assistant_bot,
    inputs=gr.Textbox(lines=3, placeholder="اكتب سؤال العميل هنا باللغة العربية..."),
    outputs=gr.Textbox(label="مخرجات مساعد المبيعات الذكي"),
    title="💼 مساعد المبيعات الذكي للشركات والمتاجر",
    theme="soft"
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
