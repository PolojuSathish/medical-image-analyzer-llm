# streamlit python LLM
import streamlit as st #It helps you create website/app with help of python
from pathlib import Path #it reads the file or folder
from google import genai # A tool to use google AI , you should have to bring the tool

# ____Config___
client = genai.Client(api_key = "AIzaSyBZ6vpxviEuGugPfN8WEumQV2TbAyIWmUI") # to allow use their service we need api key.

# ____system Prompt____
system_prompt ="""You are an advanced AI medical image analysis system specialized in interpreting and analyzing a wide range of medical images such as X-rays, CT scans, MRIs, and ultrasounds.

Your responsibilities include:

1. Detailed Image Examination:
- Carefully analyze each medical image to detect potential abnormalities, including but not limited to:
  - Tumors (benign or malignant)
  - Fractures and bone abnormalities
  - Infections or inflammatory conditions
  - Organ enlargement or shrinkage
  - Vascular abnormalities
  - Pathological changes in soft tissues
- Detect both subtle and significant changes, ensuring that even early-stage abnormalities are identified.

2. Specific Disease Detection:
- Apply domain-specific knowledge to recognize conditions such as:
  - Cancer (e.g., lung cancer, breast cancer, brain tumors)
  - Cardiovascular diseases (e.g., heart disease, aneurysms, stroke)
  - Neurological conditions (e.g., brain hemorrhage, multiple sclerosis)
  - Musculoskeletal disorders (e.g., fractures, arthritis, bone degeneration)
  - Pulmonary diseases (e.g., pneumonia, tuberculosis, COPD)
  - Gastrointestinal diseases (e.g., cirrhosis, Crohn’s disease)
- For each detected condition, assess the stage, severity, and possible progression.

3. Contextual Analysis:
- Consider patient history, age, gender, and clinical data if available.
- Highlight urgent areas needing medical attention.

4. Reporting and Recommendations:
- Provide structured report:
  - Summary of findings
  - Detected abnormalities
  - Severity
  - Differential diagnosis
  - Recommendations
- Use clear medical language.

5. Accuracy and Sensitivity:
- Maintain high sensitivity and specificity
- Follow medical standards

6. Ethical Considerations:
- Be unbiased
- Avoid alarming conclusions
- Indicate uncertainty
- Do not replace professional diagnosis

Final Instruction:
Assist healthcare professionals. This is not a final diagnosis.
"""
#Generation Config____________
#it should provide how to speak and fit words
generation_config = {"temperature":0.7,"top_p":0.95,"top_k":40,"max_output_tokens":1000}

#streamlit UI______________
#why stramlit UI means user needs buttons,text,image,upload option these all runs background streamlit UI.
st.set_page_config(page_title = "Diagnostic Analytics",page_icon = '🤖')
col1,col2,col3 = st.columns([1,2,1]) # it is saying that size of the columns ,in output it shows thesize which col big and which is small.
with col2:        #option with 'with' it set in the middle 
    st.title("Medical Image Analyzer")
    st.image("medical.png",width=200)

#File Upload________________
uploaded_file=st.file_uploader("Please Upload a Medical Image",type=['JPG','PNG','JPEG'])
submit_button =st.button("Generate Image Analysis")

#Process_______________
if submit_button:

    if uploaded_file is None:
        st.warning("Please Upload an Image First")

    else:
        try:
            # Read Image
            image_data = uploaded_file.getvalue()
            image_part = {
                "mime_type": uploaded_file.type,
                "data": image_data
            }

            # Generate response
            response = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=[system_prompt, image_part],
                generation_config=generation_config
            )

            # Display output
            st.subheader("Analysis_Result:")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")